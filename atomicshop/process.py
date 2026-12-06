import os
import functools
from typing import Union
import shlex
import subprocess
import shutil

from .print_api import print_api
from .inspect_wrapper import get_target_function_default_args_and_combine_with_current
from .basics import strings
from .wrappers import ubuntu_terminal
from .wrappers.psutilw import processes

if os.name == 'nt':
    from . import get_process_list


class MultipleProcessesFound(Exception):
    pass


def is_command_exists(cmd: str) -> bool:
    """
    The function checks if the command exists in the system.
    :param cmd: string, the command to check.
    :return: bool, True if the command exists, False otherwise.

    With this you can also check if the command is in the PATH environment variable.
    Example:
    print(is_command_exists('7z'))  # C:\\Program Files\\7-Zip\\7z.exe
    """

    if shutil.which(cmd):
        return True
    else:
        return False


def process_execution_decorator(function_name):
    @functools.wraps(function_name)
    def wrapper_process_execution_decorator(*args, **kwargs):
        # Put 'args' into 'kwargs' with appropriate key.
        # args, kwargs = put_args_to_kwargs(function_name, *args, **kwargs)
        args, kwargs = get_target_function_default_args_and_combine_with_current(function_name, *args, **kwargs)

        try:
            # print_api(message=f"Reading file: {kwargs['file_path']}", **kwargs)
            return function_name(**kwargs)
        # If the main command doesn't exist or cmd/bash can't execute it, 'FileNotFoundError' exception will raise.
        except FileNotFoundError:
            # The first entry in the list is the executable itself that is missing. If the main executable has files
            # as input or output, you will not get python exception, rather you will get error message from the process.
            print_api(f'Executable non-existent: [{kwargs["cmd"][0]}]', color="red", error_type=True, **kwargs)
            return None

    return wrapper_process_execution_decorator


@process_execution_decorator
def execute_in_new_window(
        cmd: Union[list, str],
        shell: bool = False,
        wsl: bool = False,
        **kwargs
):
    """
    The function executes list of arguments 'cmd' including the process in a new terminal window.
    Non-Blocking.

    :param cmd: List of commands. Can be string (full command line), that will be converted to list.
    :param shell: boolean, that sets if cmd will be used to execute the command.
    :param wsl: boolean, that sets if the command is executed with WSL.
    :return: Popen object of opened process.
    """

    cmd = _execution_parameters_processing(cmd, wsl)

    executed_process = subprocess.Popen(cmd, shell=shell, creationflags=subprocess.CREATE_NEW_CONSOLE)
    return executed_process


def execute_script(
        script: str,
        check: bool = True,
        shell: bool = False,
        executable: Union[str, None] = '',
        as_regular_user: bool = False
):
    """
    The function executes a batch script bash on Linux or CMD.exe on Windows.
    :param script: string, script to execute.
    :param check: check=True: When this is set, if the command executed with subprocess.run() returns a non-zero
        exit status (which usually indicates an error), a subprocess.CalledProcessError exception will be raised.
        This is useful for error handling, as it lets you know if something went wrong with the command's execution.
        Without check=True, subprocess.run() will not raise an exception for non-zero exit codes, and you would have
        to check the return code manually if you want to handle errors.
    :param shell: shell=True: This parameter allows you to pass a string command
        (just as you would type it in the shell) directly to subprocess.run().
        When shell=True, the specified command will be executed through the shell, giving you access to shell features
        like shell pipes, filename wildcards, environment variable expansion, and expansion of ~ to a user's
        home directory. However, using shell=True can be a security hazard, especially when combining it with
        untrusted input, as it makes the code susceptible to shell injection attacks.
        It's generally safer to use shell=False (the default) and pass your arguments as a list of strings.
        shell=True allows you to execute complex shell commands, including those with multiple statements,
        directly in Python, just as you would in a bash script.
        'cd' is shell-specific functionality.
        Without shell=True, the Python subprocess module would not understand the command "cd <directory>" as it's
        not an executable but a shell built-in command.
    :param executable: string, the executable that will be used to run the script.
        If not provided, the default shell will be used.
    :param as_regular_user: boolean, if True, the script will be executed as a regular user with:
        'sudo -u <username> <script>'
        but in this context as:
        'sudo -u {os.getlogin()} <script>'
        This is useful when you want to execute a script as a regular user, but you are running the script with sudo.
        Sometimes even if you try to use os.setuid() to change the user, it will not work, since the script is executed
        with sudo.
    :return: None if execution was successful, subprocess.CalledProcessError string if not.
    """

    if executable == '':
        if os.name == 'nt':
            executable = 'cmd.exe'
        elif os.name == 'posix':
            executable = '/bin/bash'
        else:
            raise OSError(f'OS not supported: {os.name}')

    if as_regular_user:
        script = ubuntu_terminal.get_command_execution_as_sudo_executer(script)
        # script = f'sudo -u {os.getlogin()} {script}'

    try:
        subprocess.run(script, check=check, shell=shell, executable=executable)
        return None
    except subprocess.CalledProcessError as e:
        return e


def _execution_parameters_processing(cmd: Union[list, str], wsl: bool = False):
    """
    The function processes the execution parameters for the 'execute_' functions.

    :param cmd: List of commands. Can be string (full command line), that will be converted to list.
    :param wsl: boolean, that sets if the command is executed with WSL.
    :return: list, of commands, that will be passed to 'subprocess.Popen' function.
    """

    if isinstance(cmd, str):
        cmd = shlex.split(cmd)

    if wsl:
        cmd = ['wsl'] + cmd

    return cmd


def safe_terminate(popen_process: subprocess.Popen):
    # Terminate the process with 'Popen' api.
    popen_process.terminate()
    # And wait for it to close.
    popen_process.wait()


def get_running_processes_by_cmdline_pattern(
        pattern: str,
        cmdline_case_insensitive: bool = False,
        first: bool = False,
        prefix_suffix: bool = False
) -> list:
    """
    The function matches specified string pattern including wildcards against all the currently running processes'
    command lines.

    :param pattern: string, the pattern that we will search in the command line list of currently running processes.
    :param cmdline_case_insensitive: boolean,
        True, the pattern and the command line will be matched case-insensitive.
    :param first: boolean, that will set if first pattern match found the iteration will stop, or we will return
        the list of all command lines that contain the pattern.
    :param prefix_suffix: boolean. Check the description in 'match_pattern_against_string' function.

    :return: list, of command lines that contain the pattern.
    """

    # Get the list of all the currently running processes.
    get_process_list_instance = get_process_list.GetProcessList(get_method='psutil', connect_on_init=True)
    processes = get_process_list_instance.get_processes(as_dict=False)

    # Iterate through all the current process, while fetching executable file 'name' and the command line.
    # Name is always populated, while command line is not.
    matched_cmdlines: list = list()
    for process in processes:
        # Check if command line isn't empty and that string pattern is matched against command line.
        if process['cmdline']:
            is_pattern_matched = strings.match_pattern_against_string(
                pattern, process['cmdline'], case_insensitive=cmdline_case_insensitive, prefix_suffix=prefix_suffix)
            if is_pattern_matched:
                matched_cmdlines.append(process)
                # If 'first' was set to 'True' we will stop, since we found the first match.
                if first:
                    break

    return matched_cmdlines


def kill_process_by_filename_pattern(pattern: str):
    running_processes = get_running_processes_by_cmdline_pattern(
        pattern, first=False, prefix_suffix=True, cmdline_case_insensitive=True)

    processes_found: int = len(running_processes)

    if processes_found > 1:
        raise MultipleProcessesFound(f"[{processes_found}] processes found with pattern '{pattern}'.")
    elif processes_found == 1:
        processes.kill_process_by_pid(running_processes[0]['pid'])


def run_powershell_command(
        command: str
):
    try:
        result = subprocess.run(["powershell", "-Command", command], capture_output=True, text=True, check=True)
        if result.stdout:
            print_api(result.stdout)
        if result.stderr:  # PS can write warnings to stderr even on success
            print_api(result.stderr, color='yellow')
        return result.stdout
    except subprocess.CalledProcessError as e:
        # e.stderr and e.stdout are populated because capture_output=True
        msg = (e.stderr or e.stdout or f"PowerShell exited with code {e.returncode}")
        print_api(msg, color='red', error_type=True)
        return msg


"""
subprocess.Popen and subprocess.run are both functions in Python's subprocess module used for executing shell commands, 
but they serve different purposes and offer different levels of control over command execution.

subprocess.Popen:
Flexibility and Control: Popen is more flexible and provides more control over how a command is executed. 
It is used for more complex subprocess management.
Asynchronous Execution: When you use Popen, it does not wait for the command to complete; instead, it starts 
the process and moves on to the next line of code. 
This is useful for running a process in the background while your Python script does other things.
I/O Streams: It gives you the ability to interact with the standard input (stdin), standard output (stdout), 
and standard error (stderr) streams of the command.
Manual Management: With Popen, you need to manage the process' termination (using process.wait() or 
process.communicate()), which gives you the ability to handle the process's output and errors in a more 
controlled manner.

Example Usage:
import subprocess
process = subprocess.Popen(['ls', '-l'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
stdout, stderr = process.communicate()

subprocess.run:
Simplicity and Convenience: run is a simpler and more convenient interface for basic subprocess management. 
It is suitable for more straightforward use cases where you just want to execute a command and wait for it to finish.
Synchronous Execution: It waits for the command to complete and then returns a CompletedProcess instance. 
This instance contains information like the command's output, error message, and return code.
Less Control: run does not give direct access to the command's I/O streams while it is running.
Automatic Management: It automatically waits for the command to complete and provides the output/error after 
completion, simplifying error handling and output retrieval.

Example Usage:
import subprocess
result = subprocess.run(['ls', '-l'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
print(result.stdout)

In summary, subprocess.Popen is more suitable for complex scenarios where you need more control over subprocess 
execution and interaction. In contrast, subprocess.run is designed for simpler use cases where you just want to 
run a command, wait for it to complete, and maybe get its output.
"""
