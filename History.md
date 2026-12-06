<!-- HISTORY -->
## History

* 3.14.31 - 06.12.2026
  * Removed unused code. Modules: 'file_io/xmls', 'venvs', 'wrappers/dockerw', 'wrappers/pipw'. Functions: basics/booleans 'convert_string_to_bool'; basics/bytes_arrays 'find_position', 'read_bytes_from_position'; basics/classes 'get_list_of_classes_in_module'; basics/lists 'get_the_most_frequent_element_from_list'; basics/numbers 'convert_bytes_to_readable'; basics/strings 'multiple_splits_by_delimiters'; file_io/jsons 'convert_json_string_to_dict'; filesystem 'get_home_directory', 'get_file_name_with_extension', 'remove_empty_directories', 'move_folder_contents_to_folder', 'find_duplicates_by_hash', 'is_any_file_in_list_open_by_process', 'is_file_open_by_process', 'create_ubuntu_desktop_shortcut'; permissions/ubuntu_permissions 'detect_current_user', 'set_executable', 'set_trusted_executable', 'set_xfce_exe_checksum'; process 'execute_with_live_output'; wrappers/psutilw/memories 'get_total_ram'; wrappers/ubuntu_terminal 'install_packages'. Code that imports any of these must keep its own copy.
  * Dependencies - 'dkinst' and 'docker' removed; 'rich==14.2.0' added as a direct dependency (it is imported by mitm/engines/create_module_template and wrappers/ubuntu_terminal).
* 3.14.30 - 24.11.2026
  * wrappers/socketw/dns_server, mitm/config_static, mitm/mitm_main - DNS requests that are forwarded to the forwarding DNS service are sent from a pool of up to 50 threads, so a forwarding service that does not answer no longer delays the answers to other DNS requests (before, all requests waited, up to 30 seconds per unanswered request). Each attempt waits 2 seconds (was 5) and there are 2 attempts (was 6); if the forwarding service does not answer, the request is sent to the fallback '1.1.1.1'. The values are in config_static.DNSServer ('forwarding_dns_service_timeout', 'dns_service_retries', 'forwarding_dns_service_fallback_ipv4_list'), not in config.toml.
* 3.14.29 - 16.11.2026
  * mitm/connection_thread_worker, wrappers/socketw/receiver - on the first message of a TLS client, the receive errors ConnectionRefusedError, ConnectionAbortedError, ConnectionResetError and TimeoutError are written to the statistics and the log with the 'SSLErrorCustomFirst' prefix (e.g. 'SSLErrorCustomFirstTimeoutError'; new classes, subclasses of ssl.SSLError). On later messages, on non-TLS connections and on the service side the names are unchanged.
  * wrappers/socketw/receiver - fixed the 'SSLErrorCustomFirstZeroByte' text of 3.14.28: the message was written as a tuple, "('Client closed ...',)"; now it is the plain message.
* 3.14.28 - 16.11.2026
  * mitm/connection_thread_worker, wrappers/socketw/receiver - new 'SSLErrorCustomFirstZeroByte' error (subclass of ssl.SSLError): when a TLS client finishes the handshake and closes the connection without sending any data on its first message, the 'client_receive' statistics row (request 0 bytes) gets this error and it is logged as critical. Before, the row had no error. Non-TLS connections and a close after the first message are unchanged.
* 3.14.27 - 16.11.2026
  * mitm/engines/__parent/recorder___parent - in offline mode the responder's response is written to the pcap file as a server to client packet (before, only the client's request was written). Online recording is unchanged.
* 3.14.26 - 01.11.2026
  * wrappers/pyopensslw, wrappers/certauthw/certauth - CA and server certificates (and certificate requests) are built with cryptography's builders: pyOpenSSL 26.4.0 removed X509Extension, X509Req and X509.add_extensions, so creating any certificate failed with it. The certificates are the same as before and are still returned as pyOpenSSL X509 / PKey objects. 'generate_certificate_signing_request' now returns a cryptography CertificateSigningRequest. 'get_root_PKCS12' works again (pyOpenSSL 26.0.0 had removed crypto.PKCS12).
  * Dependencies - 'cryptography>=46.0.5,<51' and 'pyopenssl>=26.0.0,<26.5' instead of exact pins, so the versions FACT pins (cryptography 50.0.1, pyopenssl 26.4.0) also satisfy atomicshop and 'pip install -U atomicshop' no longer switches them back. Tested with both ends.
* 3.14.25 - 29.10.2026
  * http_parse - the request/response body is read also when the Content-Length header name is not written exactly 'Content-Length' (e.g. lowercase 'content-length'); before, 'body' and 'content_length' stayed None. A response with 'Content-Length: 0' gets an empty body instead of the whole response.
* 3.14.24 - 22.10.2026
  * mitm/ssh_broker, mitm/config_static - healthy hosts share one fixed pool of 16 threads again (each host up to 3 SSH connections; its extra requests wait in the host's own line, not in a pool thread). A host whose lookup fails gets its own thread until a lookup succeeds, then returns to the pool; on its own thread it is answered without SSH for 30 seconds after 3 failed lookups in a row. Unused SSH connections and idle problem-host threads close after 5 minutes, and a problem host is forgotten after 24 hours without requests. The values are in config_static.ProcessName (ssh_*), not in config.toml.
* 3.14.23 - 22.10.2026
  * mitm/ssh_broker - every target host has its own request queue and 3 worker threads, each with its own SSH connection, so a slow or unreachable host no longer delays process-name lookups of other hosts. After 3 failed lookups in a row a host is answered without SSH for 30 seconds, then one lookup re-tests it. Requests whose TCP server already stopped waiting are skipped.
* 3.14.22 - 18.10.2026
  * basics/multiprocesses - 'MultiProcessorRecursive' removed. Its only user (FDB) keeps its own fixed copy; this one re-raised worker errors inside the pool's result thread, which killed the thread and hung the next run_process(). The unused 'threading' import was removed with it.
* 3.14.21 - 11.10.2026
  * mitm/engines/create_module_template - new engine files and engine_config.toml are written as UTF-8 instead of the Windows code page (a non-ASCII character from the reference became an invalid byte such as 0x92; a non-ASCII engine name crashed the template).
  * mitm/engines/__reference_general/responder___reference_general - typographic quotes in a comment replaced with ASCII.
* 3.14.20 - 11.10.2026
  * mitm/import_config, mitm/config_static, mitm/mitm_main, wrappers/socketw/certificator, wrappers/socketw/sni, wrappers/socketw/socket_wrapper - config.toml [certificates] keys renamed to 'reuse_server_socket_certificate' / 'reuse_server_socket_certificate_download_directory' (old 'sni_get_server_certificate_from_server_socket' / 'sni_server_certificate_from_server_socket_download_directory' are still read as a fallback); SocketWrapper / SNISetup / Certificator parameters renamed the same way.
  * mitm/mitm_main - exit cleanup no longer touches the network adapter when startup failed before the adapter was resolved (e.g. config load error).
* 3.14.19 - 08.10.2026
  * mitm/pcap_worker - daily pcapng files of all engines are closed right after midnight, not at each engine's first packet of the new day (yesterday's file can be moved at once).
* 3.14.18 - 06.10.2026
  * mitm/connection_thread_worker, mitm/message, wrappers/socketw/socket_wrapper, wrappers/socketw/statistics_csv - removed the client IP reverse-DNS (hostname) lookup; statistics.csv no longer has the source_host column.
* 3.14.17 - 01.10.2026
  * mitm/initialize_engines, mitm/mitm_main, mitm/engines/create_module_template, wrappers/socketw/dns_server, wrappers/socketw/socket_wrapper - per-engine source_ip filter in engine_config.toml [engine] section.
* 3.14.16 - 03.08.2026
  * mitm/import_config, mitm/initialize_engines - the duplicate [domain:port] warning is reported once from the engine config checks instead of once per TCP server process.
* 3.14.15 - 03.08.2026
  * mitm/initialize_engines, mitm/import_config - duplicate [domain:port] entries in engine config are ignored instead of binding the same address twice, and reported at startup.
* 3.14.14 - 20.07.2026
  * mitm/initialize_engines, mitm/mitm_main, mitm/import_config, mitm/engines/create_module_template - per-engine get_process_name override in engine_config.toml [process_name] section.
* 3.14.11 - 21.06.2026
  * dependencies - pyopenssl, cryptography version alignment.
* 3.14.10 - 16.06.2026
  * mitm/initialize_engines.py, wrappers/socketw/dns_server - fixes and improvements.
* 3.14.9 - 07.05.2026
  * wrappers/pyopensslw - fixes.
* 3.14.8 - 29.04.2026
  * Reverted POC ALPN from 3.14.5.
* 3.14.7 - 19.04.2026
  * mitm - improvements.
* 3.14.6 - 19.04.2026
  * mitm/statistic_analyzer_helper/moving_average_helper - fixes.
* 3.14.5 - 14.04.2026
  * wrappers/socketw, mitm/connection_thread_worker - fixes.
* 3.14.4 - 09.04.2026
  * dependencies update.
  * mitm/statistic_analyzer, mitm/statistic_analyzer - fixes.
* 3.14.3 - 09.04.2026
  * wrappers/socketw/dns_server - fixes and improvements.
* 3.14.2 - 09.04.2026
  * mitm/import_config - fixes
* 3.14.1 - 09.04.2026
  * wrappers/cryptographyw - fixes
* 3.14.0 - 09.04.2026
  * wrappers/socketw/socket_wrapper - fixes and improvements.
* 3.13.20 - 06.04.2026
  * networks - fixes and improvements.
* 3.13.18-3.13.19 - 02.04.2026
  * dependencies update.
* 3.13.17 - 30.03.2026
  * a_mains, mitm, wrappers/socketw/process_getter - fixes and improvements.
* 3.13.14-3.13.16 - 30.03.2026
  * a_mains/install_ca_certificate, a_mains/set_default_dns_gateway - improvements.
* 3.13.13 - 26.03.2026
  * ssh_remote, wrappers/socketw/socket_client - fixes.
* 3.13.12 - 24.03.2026
  * mitm, websocket_parse - fixes and improvements.
* 3.13.11 - 22.03.2026
  * Updated dependencies.
* 3.13.10 - 19.03.2026
  * process_poller/simple_process_pool - fixes.
* 3.13.9 - 19.03.2026
  * mitm/connection_thread_worker - fixes.
* 3.13.7-3.13.8 - 18.03.2026
  * mitm/pcap_worker - fixes.
* 3.13.6 - 18.03.2026
  * mitm/pcap_worker - fixes.
* 3.13.5 - 17.03.2026
  * wrappers/socketw/socket_base - fixes and improvements.
* 3.13.4 - 17.03.2026
  * mitm, wrappers/socketw/socket_client - fixes and improvements.
* 3.13.3 - 16.03.2026
  * mitm - fixes and improvements.
* 3.13.2 - 11.03.2026
  * mitm/connection_thread_worker, wrappers/socketw - fixes.
* 3.13.1 - 11.03.2026
  * mitm/import_config - fixes.
* 3.13.0 - 06.03.2026
  * mitm - fixes and improvements.
* 3.12.8 - 04.03.2026
  * wrappers/socketw - fixes and improvements.
* 3.12.7 - 04.03.2026
  * wrappers/dockerw/dockerw - fixes and improvements.
* 3.12.6 - 02.03.2026
  * file_io/tomls, mitm/engines/__parent/recorder___parent, web_apis/google_llm, wrappers/psutilw/processes, wrappers/pywin32w/win_event_log/subscribe - fixes and improvements.
* 3.12.5 - 23.02.2026
  * pyproject.toml - dependencies update.
* 3.12.4 - 17.02.2026
  * a_mains/get_local_tcp_ports, a_mains/process_from_port, mitm/ssh_tester, wrappers/ubuntu_terminal - fixes and improvements.
* 3.12.3 - 09.02.2026
  * setuptools dependency fix.
* 3.12.2 - 05.02.2026
  * mitm/statistic_analyzer, mitm/statistic_analyzer_helper/moving_average_helper - improvements.
* 3.12.1 - 02.02.2026
  * wrappers/pywin32w/win_event_log - improvements. 
* 3.12.0 - 02.02.2026
  * mitm/mitm_main, process_poller/simple_process_pool, wrappers/pywin32w/win_event_log - fixes and improvements.
* 3.11.7 - 26.01.2026
  * mitm/mitm_main - improvements.
* 3.11.6 - 26.01.2026
  * mitm/statistic_analyzer* - fixes and improvements.
* 3.11.5 - 21.01.2026
  * mitm/mitm_main, wrappers/socketw/socket_base - fixes.
* 3.11.4 - 20.01.2026
  * wrappers/socketw/socket_wrapper - fixes.
* 3.11.3 - 19.01.2026
  * wrappers/socketw/dns_serve - improvements.
* 3.11.2 - 19.01.2026
  * basics/dicts, mitm, wrappers/socketw/dns_server - fixes and improvements.
* 3.11.1 - 08.01.2026
  * mitm/mitm_main - fixes.
* 3.11.0 - 08.01.2026
  * mitm, wrappers/socketw/socket_wrapper - fixes and improvements.
* 3.10.5 - 06.01.2026
  * mitm/centered_settings - fixes.
* 3.10.4 - 06.01.2026
  * mitm - fixes.
* 3.10.3 - 05.01.2026
  * mitm/connection_thread_worker - fixes.
* 3.10.2 - 05.01.2026
  * mitm/engines/create_module_template, web_apis/google_llm - improvements.
* 3.10.1 - 04.01.2026
  * mitm/engines/create_module_template - improvements.
* 3.10.0 - 29.12.2025
  * mitm, certificates, ssh_remote, networks, wrappers/netshw - fixes and improvements.
* 3.9.3 - 23.12.2025
  * mitm - improvements.
* 3.9.1-2 - 22.12.2025
  * mitm - fixes.
* 3.9.0 - 22.12.2025
  * dns, mitm, wrappers, networks, ssh_remote - fixes and improvements.
* 3.8.9 - 09.12.2025
  * wrappers/socketw/receiver - fixes.
  * pyproject.toml - dependencies update.
* 3.8.8 - 04.12.2025
  * mitm/ssh_tester - new release.
* 3.8.7 - 04.12.2025
  * a_mains/get_local_tcp_ports, wrappers/socketw/socket_wrapper - fixes and improvements.
* 3.8.6 - 04.12.2025
  * wrappers/socketw/socket_wrapper, ssh_remote - fixes and improvements.
  * Added a_mains/get_local_tcp_ports
* 3.8.5 - 02.12.2025
  * wrappers/socketw/get_process - fixes.
* 3.8.4 - 02.12.2025
  * package_mains_processor, ssh_remote, wrappers/socketw/get_process - fixes.
* 3.8.3 - 01.12.2025
  * wrappers/socketw, package_mains_processor - fixes and improvements.
  * Some mains directories and files were renamed for better clarity.
* 3.8.1 - 30.11.2025
  * permissions/ubuntu_permissions - improvements.
* 3.8.0 - 27.11.2025
  * script_as_string_processor, ssh_remote, ssh_scripts, wrappers/socketw - fixes and improvements.
* 3.7.1-2 - 25.11.2025
  * wrappers/socketw/socket_wrapper - improvements.
* 3.7.0 - 19.11.2025
  * mitm, wrappers/socketw - fixes and improvements.
* 3.6.4-5 - 18.11.2025
  * mitm, wrappers/loggingw, wrappers/socketw - fixes and improvements.
* 3.6.3 - 17.11.2025
  * wrappers/socketw/socket_wrapper, ssh_remote - fixes.
* 3.6.2 - 16.11.2025
  * wrappers/factw - fixes.
* 3.6.0-1 - 13.11.2025
  * wrappers/pywin32w/win_event_log - improvements.
* 3.5.5 - 10.11.2025
  * mitm/mitm_main, python_functions - fixes.
* 3.5.4 - 10.11.2025
  * web_apis/google_llm - updated to the new Google generative ai api.
* 3.5.3 - 30.10.2025
  * mitm/recs_files - improvements.
* 3.5.2 - 29.10.2025
  * wrappers/socketw/creator - fixes.
* 3.5.0-1 - 27.10.2025
  * Code and libraries dependencies cleaning.
* 3.4.0-2 - 23.10.2025
  * mitm, wrappers/socketw - fixes and improvements.
* 3.3.28-29 - 15-16.10.2025
  * mitm/mitm_main - improvements.
* 3.3.27 - 12.10.2025
  * ssh_remote, wrappers/socketw/socket_wrapper - fixes.
* 3.3.24-3.3.26 - 09-12.10.2025
  * wrappers/socketw/socket_wrapper - fixes.
* 3.3.23 - 02.10.2025
  * web - fixes.
* 3.3.22 - 30.09.2025
  * web - fixes.
* 3.3.21 - 29.09.2025
  * wrappers/githubw - fixes.
* 3.3.20 - 29.09.2025
  * pip-system-certs - removed from pyproject.toml
* 3.3.19 - 28.09.2025
  * mitm/connection_thread_worker, wrappers/socketw/creator - fixes and improvements.
* 3.3.18 - 28.09.2025
  * mitm/statistic_analyzer, mitm/statistic_analyzer_helper/moving_average_helpe - fixes and improvements.
* 3.3.17 - 21.09.2025
  * mitm, wrappers/socketw - fixes and improvements.
* 3.3.16 - 21.09.2025
  * ssh_remote, wrappers/loggingw - fixes and improvements.
* 3.3.15 - 11.09.2025
  * process, web, wrappers/loggingw/reading - fixes.
* 3.3.14 - 10.09.2025
  * web, pyproject.toml - fixes, dependencies update.
* 3.3.13 - 09.09.2025
  * wrappers/mongodbw, wrappers/ubuntu_terminal - fixes and improvements.
* 3.3.12 - 08.09.2025
  * mitm - improvements in statistic_analyzer.
* 3.3.11 - 06.09.2025
  * Enable_sslkeylogfile_env_to_client_ssl_context is True. Now we write under /logs/sslkeylog.txt.
* 3.3.9-3.3.10 - 04.09.2025
  * networks - improvements.
  * wrappers/socketw/dns_server - error handling improvements.
* 3.3.8 - 04.09.2025
  * wrappers/socketw/socket_wrapper - bug fix.
* 3.3.7 - 04.09.2025
  * mitm/engines/create_module_template - bug fix.
* 3.3.6 - 31.08.2025
  * networks - fixes and improvements.
* 3.3.5 - 30.08.2025
  * Old files cleaning.
* 3.3.4 - 28.08.2025
  * wrappers/githubw, wrappers/socketw/sni - fixes and improvements.
* 3.3.3 - 25.08.2025
  * mitm/mitm_main, networks, wrappers/dockerw/install_docker, wrappers/pycharmw/ubuntu, wrappers/socketw/sni - fixes and improvements.
* 3.3.2 - 10.08.2025
  * basics/argparse_template, certificates, filesystem, mitm, wrappers/certauthw/certauth, wrappers/cryptographyw, wrappers/playwrightw/engine, wrappers/pyopensslw, wrappers/socketw, project.toml - fixes and improvements.
* 3.3.0-3.3.1 - 31.07.2025
  * basics/multiprocesses, config_init, mitm, wrappers/loggingw/loggingw, wrappers/socketw - fixes and improvements.
* 3.2.13 - 15.07.2025
  * wrappers/factw/install/pre_install_and_install_before_restart - fixes.
* 3.2.12 - 15.07.2025
  * wrappers/dockerw/install_docker, wrappers/factw/install/pre_install_and_install_before_restart - fixes.
* 3.2.11 - 15.07.2025
  * basics/strings, mitm/connection_thread_worker - fixes and improvements.
* 3.2.10 - 13.07.2025
  * pyproject.toml - added pywintrace from git.
* 3.2.9 - 03.07.2025
  * mitm/engines/__parent/recorder___parent - fixes.
* 3.2.8 - 03.07.2025
  * mitm/engines/__parent/recorder___parent - fixes.
* 3.2.7 - 03.07.2025
  * basics/tracebacks, mitm/recs_files - fixes.
* 3.2.6 - 03.07.2025
  * mitm, wrappers/socketw/dns_server - fixes.
* 3.2.5 - 30.06.2025
  * mitm/connection_thread_worker - fixes.
* 3.2.4 - 26.06.2025
  * mitm - fixes and improvements.
* 3.2.3 - 25.06.2025
  * mitm, wrappers/pywin32w/wmis/wmi_helpers - fixes and improvements.
* 3.2.2 - 25.06.2025
  * wrappers/socketw/dns_server - fixes.
* 3.2.1 - 25.06.2025
  * mitm - fixes.
* 3.2.0 - 25.06.2025
  * mitm, wrappers/socketw - new features and fixes.
* 3.1.14 - 23.06.2025
  * mitm/connection_thread_worker, wrappers/dockerw/dockerw - fixes and improvements.
* 3.1.13 - 19.06.2025
  * wrappers/dockerw - improvements.
* 3.1.12 - 19.06.2025
  * git corrections
* 3.1.11 - 19.06.2025
  * dependencies update.
* 3.1.10 - 17.06.2025
  * wrappers/githubw - improvements.
* 3.1.9 - 12.06.2025
  * dns, wrappers/winregw/winreg_network, wrappers/netshw - fixes and improvements.
* 3.1.8 - 11.06.2025
  * networks, wrappers/pywin32w/wmis - fixes.
* 3.1.7 - 09.06.2025
  * pyproject.toml - dependencies updated.
* 3.1.6 - 05.06.2025
  * web, wrappers/pycharmw/win - fixes and improvements.
* 3.1.5 - 29.05.2025
  * networks, wrappers/pywin32w/wmis/msft_netipaddress - fixes and improvements.
* 3.1.4 - 29.05.2025
  * web_apis/google_llm - fixes and improvements.
* 3.1.3 - 28.05.2025
  * wrappers/dockerw/dockerw - fixes.
* 3.1.2 - 27.05.2025
  * mitm/connection_thread_worker, wrappers/mongodbw/mongodbw, wrappers/socketw/socket_wrapper - fixes and improvements.
* 3.1.1 - 25.05.2025
  * mitm - fixes and improvements.
* 3.1.0 - 25.05.2025
  * mitm - new features and fixes.
* 3.0.2 - 25.05.2025
  * mitm/initialize_engines, wrappers/socketw/socket_wrapper - fixes
* 3.0.1 - 22.05.2025
  * mitm/import_config - bugfix
* 3.0.0 - 22.05.2025
  * Major api changes in mitm, and almost all the related networking function, including wmi.
* 2.21.1 - 10.04.2025
  * mitm - fixes and improvements.
* 2.21.0 - 10.04.2025
  * mitm, wrappers/socketw - fixes and improvements.
* 2.20.08 - 27.03.2025
  * mitm, wrappers/socketw - fixes and improvements.
* 2.20.07 - 24.03.2025
  * web - fixes and improvements.
* 2.20.06 - 19.03.2025
  * mitm, wrappers/socketw - fixes and improvements.
* 2.20.05 - 19.03.2025
  * mitm, wrappers/socketw - fixes and improvements.
* 2.20.04 - 13.03.2025
  * web_apis/google_llm - fixes and improvements.
* 2.20.03 - 13.03.2025
  * mitm/connection_thread_worker - fixes and improvements.
* 2.20.02 - 05.03.2025
  * wrappers/playwrightw/scenarios - fixes and improvements.
* 2.20.01 - 05.03.2025
  * web, wrappers/playwrightw/scenarios - fixes and improvements.
* 2.20.00 - 27.02.2025
  * mitm, print_api, wrappers/loggingw, wrappers/socketw - fixes and improvements.
* 2.19.19 - 25.02.2025
  * wrappers/psutilw/networks - fixes and improvements.
* 2.19.18 - 25.02.2025
  * wrappers/psutilw/networks, wrappers/socketw - fixes and improvements.
* 2.19.17 - 23.02.2025
  * etws - fixes and improvements.
* 2.19.16 - 20.02.2025
  * file_io/tomls - fixes and improvements.
* 2.19.15 - 17.02.2025  
  * a_mains/update_config_toml - new release.
* 2.19.14 - 12.02.2025
  * process_poller/simple_process_pool - fixes and improvements.
* 2.19.13 - 11.02.2025
  * wrappers/playwrightw/scenarios - fixes and improvements.
* 2.19.12 - 09.02.2025
  * console_user_response, web, wrappers/githubw - fixes and improvements.
  * versioning - initial release.
* 2.19.11 - 06.02.2025
  * etws/trace, etws/traces/trace_dns, atomicshop/process_poller/simple_process_pool - fixes and improvements.
  * etws/traces/trace_tcp - initial release.
* 2.19.10 - 04.02.2025
  * mitm/engines/__parent/recorder___parent - fixes and improvements.
* 2.19.9 - 04.02.2025
  * etws, monitor/checks/dns, process_poller/simple_process_pool, web, web_apis/google_llm, wrappers/githubw, wrappers/pywin32w/win_event_log/subscribes - fixes and improvements.
* 2.19.8 - 28.01.2025
  * a_installs/win/robocorp, wrappers/mongodbw/mongodbw - fixes and improvements.
* 2.19.7 - 26.01.2025
  * basics/bytes_arrays, etws/trace, wrappers/ctyping/etw_winapi - fixes and improvements.
* 2.19.6 - 21.01.2025
  * a_installs/win/robocorp, wrappers/nodejsw/install_nodejs_windows - fixes and improvements.
* 2.19.5 - 21.01.2025
  * a_installs/win/robocorp, wrappers/nodejsw/install_nodejs_ubuntu - fixes and improvements.
  * a_installs/ubuntu/nodejs, a_installs/win/nodejs, wrappers/nodejsw/install_nodejs_windows - initial release.
* 2.19.4 - 21.01.2025
  * mitm/mitm_main, wrappers/pywin32w/cert_store, wrappers/socketw/socket_wrapper - fixes and improvements.
* 2.19.3 - 20.01.2025
  * mitm/connection_thread_worker, wrappers/socketw/receiver - fixes and improvements.
* 2.19.2 - 19.01.2025
  * basics/multiprocesses - fixes and improvements.
* 2.19.1 - 19.01.2025
  * basics/multiprocesses - fixes and improvements.
* 2.19.0 - 17.01.2025
  * mitm, wrappers/githubw - fixes and improvements.
  * a_installs/win/robocorp - initial release.
* 2.18.34 - 15.01.2025
  * filesystem - fixes and improvements.
* 2.18.33 - 15.01.2025
  * mitm/initialize_engines - fixes and improvements.
* 2.18.31-2.18.32 - 15.01.2025
  * filesystem - fixes and improvements.
* 2.18.30 - 15.01.2025
  * filesystem - fixes and improvements.
* 2.18.29 - 15.01.2025
  * basics/multiprocesses, filesystem, permissions/ubuntu_permissions - fixes and improvements.
* 2.18.28 - 13.01.2025
  * file_io, mitm/engines/__parent/recorder___parent - fixes and improvements.
* 2.18.27 - 12.01.2025
  * permissions/ubuntu_permissions - fixes and improvements.
* 2.18.26 - 09.01.2025
  * wrappers/dockerw/dockerw - fixes and improvements.
* 2.18.25 - 07.01.2025
  * mitm/connection_thread_worker - fixes and improvements.
* 2.18.24 - 07.01.2025
  * mitm/connection_thread_worker, wrappers/dockerw/dockerw - fixes and improvements.
* 2.18.23 - 05.01.2025
  * added 'pefile' as a dependency.
* 2.18.22 - 02.01.2025
  * wrappers/ctyping/file_details_winapi - fixes and improvements.
* 2.18.21 - 26.12.2024
  * wrappers/mongodbw/install_mongodb_ubuntu - fixes and improvements.
* 2.18.20 - 24.12.2024
  * wrappers/psutilw/processes - fixes and improvements.
  * wrappers/ctyping/file_details_winapi - initial release.
* 2.18.19 - 24.12.2024
  * web_apis/google_custom_search, web_apis/google_llm, wrappers/playwrightw/scenarios - fixes and improvements.
* 2.18.18 - 22.12.2024
  * wrappers/socketw/receiver - fixes and improvements.
* 2.18.17 - 22.12.2024
  * wrappers/socketw/receiver - fixes and improvements.
* 2.18.16 - 22.12.2024
  * filesystem, wrappers/winregw/winreg_installed_software - fixes and improvements.
* 2.18.15 - 19.12.2024
  * file_io/csvs - fixes and improvements.
* 2.18.14 - 19.12.2024
  * archiver/search_in_archive, filesystem - fixes and improvements.
* 2.18.13 - 18.12.2024
  * filesystem - fixes and improvements.
* 2.18.12 - 17.12.2024
  * wrappers/winregw/winreg_installed_software - initial release.
* 2.18.11 - 17.12.2024
  * atomicshop/mitm/connection_thread_worker - fixes and improvements.
* 2.18.10 - 04.12.2024
  * mitm - fixes and improvements.
* 2.18.8-2.18.9 - 04.12.2024
  * mitm, wrappers/playwrightw/scenarios, wrappers/pywin32w/wmis/win32networkadapter, wrappers/winregw/winreg_network - fixes and improvements.
* 2.18.7 - 03.12.2024
  * archiver, filesystem, ip_addresses, process, wrappers/mongodbw/mongodbw - fixes and improvements.
* 2.18.6 - 25.11.2024
  * permissions/ubuntu_permissions, wrappers/socketw - fixes and improvements.
* 2.18.5 - 19.11.2024
  * web_apis, wrappers/playwrightw/scenarios - fixes and improvements.
* 2.18.4 - 19.11.2024
  * mitm/mitm_main, wrappers/factw/install/install_after_restart, wrappers/mongodbw/install_mongodb_win - fixes and improvements.
* 2.18.3 - 14.11.2024
  * mitm, python_functions, websocket_parse - fixes and improvements.
* 2.18.2 - 12.11.2024
  * mitm/connection_thread_worker - fixes and improvements.
* 2.18.1 - 12.11.2024
  * mitm, wrappers/socketw - fixes and improvements.
* 2.18.0 - 07.11.2024
  * basics/ansi_escape_codes, file_io/docxs, http_parse - fixes and improvements.
  * mitm, wrappers/socketw - new functionality.
* 2.17.3 - 22.10.2024
  * mitm, wrappers/socketw - fixes and improvements.
* 2.17.2 - 21.10.2024
  * archiver/search_in_archive - fixes and improvements.
* 2.17.1 - 20.10.2024
  * venvs - new release.
* 2.17.0 - 16.10.2024
  * mitm, wrappers/socketw - new functionality.
* 2.16.48 - 15.10.2024
  * mitm, wrappers/socketw - fixes and improvements.
* 2.16.47 - 09.10.2024
  * wrappers/socketw/socket_client - fixes and improvements.
* 2.16.46 - 09.10.2024
  * mitm/connection_thread_worker, websocket_parse - fixes and improvements.
* 2.16.45 - 09.10.2024
  * archiver/search_in_archive, basics/classes, mitm, websocket_parse, wrappers/socketw/statistics_csv, wrappers/winregw/winreg_network - fixes and improvements. 
* 2.16.44 - 07.10.2024
  * file_io/docxs, wrappers/factw/install/install_after_restart - fixes and improvements.
  * websocket_parse - initial release.
* 2.16.43 - 12.09.2024
  * dns, basics/bytes_arrays, http_parse, mitm, web, wrappers/factw/install/install_after_restart, wrappers/mongodbw, wrappers/playwrightw, wrappers/winregw/winreg_network - fixes and improvements.
* 2.16.42 - 12.09.2024
  * wrappers/mongodbw, wrappers/pycharmw/ubuntu - fixes and improvements.
* 2.16.41 - 12.09.2024
  * wrappers/mongodbw/mongodbw - fixes and improvements.
* 2.16.39-40 - 12.09.2024
  * mitm, wrappers/playwrightw, wrappers/socketw/base, wrappers/ubuntu_terminal, wrappers/winregw/winreg_network - fixes and improvements.
* 2.16.37-38 - 10.09.2024
  * wrappers/socketw - fixes and improvements.
* 2.16.36 - 10.09.2024
  * basics/exceptions, mitm/connection_thread_worker, wrappers/socketw - fixes and improvements.
* 2.16.35 - 09.09.2024
  * wrappers/mongodbw/mongodbw, a_installs/ubuntu/mongodb - fixes and improvements.
* 2.16.34 - 05.09.2024
  * print_api, wrappers/loggingw/loggingw - fixes and improvements.
* 2.16.33 - 05.09.2024
  * mitm/statistic_analyzer_helper/moving_average_helper - fixes and improvements.
* 2.16.32 - 05.09.2024
  * basics/booleans, config_init, file_io, mitm, print_api, system_resource_monitor, wrappers/loggingw, wrappers/mongodbw, wrappers/nodejsw/install_nodejs, wrappers/socketw, wrappers/ctyping/win_console - fixes and improvements. 
* 2.16.31 - 01.09.2024
  * wrappers/socketw/sender - fixes and improvements.
* 2.16.30 - 01.09.2024
  * http_parse, mitm, wrappers/socketw - fixes and improvements.
* 2.16.29 - 01.09.2024
  * print_api was changed to print_api.print_api in several modules.
  * http_parse, mitm, wrappers/loggingw, wrappers/socketw, print_api - fixes and improvements.
* 2.16.28 - 30.08.2024
  * wrappers/loggingw - fixes and improvements.
* 2.16.27 - 30.08.2024
  * file_io/csvs, mitm, on_exit, print_api, wrappers/loggingw/loggingw - fixes and improvements. 
* 2.16.26 - 29.08.2024
  * mitm, wrappers/socketw - fixes and improvements.
* 2.16.25 - 29.08.2024
  * filesystem - fixes and improvements.
* 2.16.24 - 29.08.2024
  * mitm/statistic_analyzer - fixes and improvements.
* 2.16.23 - 29.08.2024
  * mitm/statistic_analyzer - fixes and improvements.
* 2.16.22 - 27.08.2024
  * mitm, ssh_remote, wrappers/loggingw, wrappers/socketw - fixes and improvements.
* 2.16.21 - 27.08.2024
  * mitm/statistic_analyzer - fixes and improvements.
* 2.16.20 - 27.08.2024
  * file_io/file_io - fixes and improvements.
* 2.16.19 - 27.08.2024
  * filesystem, mitm/recs_files, wrappers/loggingw/reading - fixes and improvements.
* 2.16.18 - 27.08.2024
  * wrappers/mongodbw - fixes and improvements.
* 2.16.17 - 26.08.2024
  * mitm/statistic_analyzer_helper/moving_average_helper, wrappers/loggingw - fixes and improvements. 
* 2.16.16 - 25.08.2024
  * wrappers/elasticsearchw, wrappers/mongodbw, wrappers/loggingw - fixes and improvements.
  * More minor fixes and code cleanup.
* 2.16.15 - 25.08.2024
  * certificates, mitm, wrappers/cryptographyw, wrappers/socketw, wrappers/pywin32w/cert_store - fixes and improvements.
* 2.16.14 - 23.08.2024
  * mitm, wrappers/socketw, wrappers/loggingw - fixes and improvements.
* 2.16.12-2.16.13 - 23.08.2024
  * file_io/docxs, filesystem, mitm, wrappers/loggingw/reading, wrappers/socketw/socket_server_tester - fixes and improvements. 
* 2.16.11 - 21.08.2024
  * dns, file_io/file_io, mitm, ssh_remote, wrappers/pywin32w/wmis, wrappers/socketw - fixes and improvements.
  * wrappers/winregw - new release.
* 2.16.10 - 21.08.2024
  * mitm/recs_files - fixes and improvements.
* 2.16.9 - 21.08.2024
  * file_io/file_io - fixes and improvements.
* 2.16.8 - 21.08.2024
  * file_io/file_io, python_file_patcher - fixes and improvements.
* 2.16.7 - 21.08.2024
  * archiver, datetimes - fixes and improvements.
* 2.16.6 - 20.08.2024
  * archiver/zips, mitm - fixes and improvements.
* 2.16.5 - 20.08.2024
  * Returned Compatibility to >= python 3.10
* 2.16.4 - 20.08.2024
  * mitm, wrappers/socketw - fixes and improvements.
* 2.16.3 - 20.08.2024
  * mitm/statistic_analyzer_helper/moving_average_helper, wrappers/loggingw/reading - fixes and improvements.
* 2.16.2 - 20.08.2024
  * mitm/statistic_analyzer_helper/moving_average_helper, urls - fixes and improvements. 
* 2.16.1 - 19.08.2024
  * permissions - refactoring, meaning the depending modules were also refactored.
* 2.16.0 - 19.08.2024
  * mitm, wrappers.socketw - Major Refactoring.
  * basics.booleans, dns, file_io.docxs, file_io.tomls, filesystem, get_process_list, wrappers.pywin32w.wmis - fixes and improvements.
* 2.15.13 - 12.08.2024
  * wrappers/socketw/dns_server - fixes and improvements.
* 2.15.12 - 11.08.2024
  * mitm/statistic_analyzer - fixes and improvements.
* 2.15.11 - 10.08.2024
  * mitm/statistic_analyzer_helper/moving_average_helper, wrappers/ctyping/msi_windows_installer/tables, wrappers/socketw/dns_server - fixes and improvements.
* 2.15.9-2.15.10 - 09.08.2024
  * archiver/sevenz_app_w, basics/tracebacks, wrappers/ctyping/msi_windows_installer/extract_msi_main - fixes and improvements.
* 2.15.8 - 08.08.2024
  * filesystem - fixes and improvements.
* 2.15.7 - 06.08.2024
  * basics/strings, process, wrappers/psutilw/processes, wrappers/sysmonw - fixes and improvements.
* 2.15.6 - 06.08.2024
  * mitm/statistic_analyzer - fixes and improvements.
* 2.15.5 - 06.08.2024
  * file_io/csvs, mitm/statistic_analyzer, wrappers/factw - fixes and improvements.
* 2.15.3-2.15.4 - 05.08.2024
  * mitm/statistic_analyzer, wrappers/loggingw/reading - fixes and improvements.
* 2.15.2 - 05.08.2024
  * wrappers/mongodbw - fixes and improvements.
* 2.15.1 - 05.08.2024
  * moved 'installs' out of 'mains'.
  * re-arrangements in 'addons'.
  * filesystem, wrappers/mongodbw, wrappers/msiw, wrappers/psutilw/processes - fixes and improvements.
* 2.15.0 - 04.08.2024
  * wrappers/mongodbw - initial release.
  * urls, web, wrappers/psutilw/networks - fixes and improvements.
* 2.14.14 - 02.08.2024
  * filesystem, wrappers/loggingw/reading - fixes and improvements.
* 2.14.13 - 01.08.2024
  * filesystem, mitm/statistic_analyzer - fixes and improvements.
* 2.14.12 - 01.08.2024
  * etws/traces/trace_dns, mitm/statistic_analyzer - fixes and improvements.
* 2.14.11 - 30.07.2024
  * basics/list_of_dicts, datetimes, filesystem, wrappers/loggingw - fixes and improvements.
  * setups - fixes.
* 2.14.10 - 29.07.2024
  * mitm/initialize_mitm_server - fixes and improvements.
  * Added 'setups' folder to the main git repository.
* 2.14.09 - 29.07.2024
  * wrappers/loggingw - fixes and improvements.
* 2.14.08 - 28.07.2024
  * wrappers/loggingw/handlers - fixes and improvements.
* 2.14.06-2.14.07 - 28.07.2024
  * datetimes, mitm, print_api, wrappers/loggingw, wrappers/socketw/dns_server, wrappers/psutilw/networks - fixes and improvements.
* 2.14.05 - 26.07.2024
  * mitm, wrappers/loggingw - fixes and improvements.
* 2.14.04 - 25.07.2024
  * datetimes, etws, file_io.csvs, mitm.statistic_analyzer, wrappers.ctyping.etw_winapi, wrappers.loggingw.reading - fixes and improvements.
* 2.14.03 - 23.07.2024
  * etws, monitor, process, wrappers.pywin32w.win_event_log, get_process_list, get_process_name_cmd_dll, process_poller - fixes and improvements.
* 2.14.02 - 21.07.2024
  * process_poller, wrappers.pywin32w.win_event_log - fixes and improvements.
* 2.14.01 - 21.07.2024
  * etws.trace, etws.traces, monitor, process_poller - fixes and improvements.
* 2.14.00 - 21.07.2024
  * etws.trace - fixes and improvements.
  * wrappers.pywin32w.win_event_log - initial release.
* 2.13.02 - 20.07.2024
  * etws, monitor, process_poller - fixes and improvements.
* 2.13.01 - 19.07.2024
  * wrappers.sysmonw - fixes and improvements.
* 2.13.00 - 19.07.2024
  * wrappers.sysmonw - initial release.
  * basics.dicts, diff_check, dns, etws, monitor, process, process_poller, wrappers.psutilw - fixes and improvements.
* 2.12.26 - 17.07.2024
  * wrappers.ctyping.etw_winapi, wrappers.loggingw.reading - fixes and improvements.
* 2.12.25 - 16.07.2024
  * etw, monitor, wrappers.ctyping.etw_winapi - fixes and improvements.
* 2.12.24 - 16.07.2024
  * on_exit, etw, monitor, process_name_cmd, process_poller
* 2.12.23 - 15.07.2024
  * etw, monitor, process_name_cmd, process_poller, scheduling - fixes and improvements.
* 2.12.22 - 10.07.2024
  * wrappers.loggingw.reading - fixes and improvements.
* 2.12.21 - 09.07.2024
  * wrappers.loggingw, mitm.initialize_mitm_server - fixes and improvements.
* 2.12.20 - 08.07.2024
  * wrappers.loggingw.loggingw - fixes and improvements.
  * startup, wrappers.pywin32w.winshell - initial release.
* 2.12.19 - 07.07.2024
  * file_io, monitor - fixes and improvements.
* 2.12.18 - 05.07.2024
  * diff_check, monitor - fixes and improvements.
* 2.12.17 - 05.07.2024
  * diff_check, monitor, timer - fixes and improvements.
* 2.12.16 - 03.07.2024
  * wrappers.loggingw.reading - fixes and improvements.
* 2.12.15 - 03.07.2024
  * diff_check, monitor, wrappers.loggingw, file_io.csvs - fixes and improvements.
* 2.12.12-2.12.14 - 03.07.2024
  * filesystem - fixes and improvements.
  * diff_check - fixes and improvements.
  * monitor - fixes and improvements.
* 2.12.11 - 02.07.2024
  * filesystem - fixes and improvements.
* 2.12.10 - 02.07.2024
  * filesystem - fixes and improvements.
* 2.12.9 - 01.07.2024
  * basics.strings - fixes and improvements on the pattern match function for case insensitive matching. The depending functions were also updated.
* 2.12.8 - 01.07.2024
  * web - fixes and improvements.
* 2.12.7 - 01.07.2024
  * web - fixes and improvements.
  * wrappers.pycharmw - fixes and improvements.
* 2.12.6 - 30.06.2024
  * wrappers.loggingw - fixes and improvements.
* 2.12.5 - 30.06.2024
  * wrappers.loggingw - fixes and improvements.
  * wrappers.pycharmw - initial release.
  * mains.installs.pycharm - initial release.
* 2.12.4 - 24.06.2024
  * basics.lists - fixes and improvements.
  * datetimes - fixes and improvements.
  * diff_check - fixes and improvements.
  * etw.dns_trace - fixes and improvements.
  * monitor.change_monitor - fixes and improvements.
  * permissions - fixes and improvements.
  * wrappers.loggingw - fixes and improvements.
* 2.12.2-2.12.3 - 18.06.2024
  * diff_check - fixes and improvements.
  * file_io.csvs - fixes and improvements
* 2.12.1 - 17.06.2024
  * file_io.csvs - fixes and improvements, including the dependable functions.
* 2.12.0 - 11.06.2024
  * filesystem - fixes and improvements.
  * permissions - fixes and improvements.
  * web - fixes and improvements.
  * wrappers.githubw - fixes and improvements.
  * wrappers.fibratusw - initial release.
  * wrappers.msiw - initial release.
* 2.11.48 - 10.06.2024
  * filesystem - added locked files check.
* 2.11.47 - 10.06.2024
  * filesystem - added locked files check.
* 2.11.46 - 10.06.2024
  * permissions - import pwd only on posix systems.
* 2.11.1-2.11.45 - 30.05.2024-07.06.2024
  * wrappers.dockerw.install_docker - fixes and improvements.
  * addons.mains - added docker installation scripts for ubuntu.
  * archiver.search_in_archive - fixed 7z search in archive.
  * permissions - fixes and improvements.
  * process - fixes and improvements.
  * wrappers.elasticsearchw - fixes and improvements.
  * wrappers.factw - fixes and improvements.
  * wrappers.nodejsw - fixes and improvements.
  * wrappers.pipw - fixes and improvements.
  * wrappers.ubuntu_terminal - fixes and improvements.
* 2.11.0 - 31.05.2024
  * process - fixes and improvements.
  * wrappers.dockerw.install_docker - added docker installation in rootless mode.
  * wrappers.ubuntu_terminal - fixes and improvements.
  * wrappers.ctyping.msi_windows_installer - initial release.
  * archiver.sevenz_app_w - initial release.
  * wrapper.olefilew - initial release.
* 2.10.8 - 09.05.2024
  * wrappers.factw.install - fixes and improvements.
  * basics.strings - fixes and improvements.
* 2.10.7 - 30.04.2024
  * file_io.docxs - fixes and improvements.
* 2.10.6 - 17.04.2024
  * system_resources - fixes and improvements.
* 2.10.5 - 17.04.2024
  * system_resources_monitor - fixes and improvements.
  * system_resources - fixes and improvements.
  * basics.multiprocesses - fixes and improvements.
* 2.10.4 - 15.04.2024
  * basics.numbers - fixes and improvements.
  * wrappers.psutilw - fixes and improvements.
  * wrappers.elasticsearchw - fixes and improvements.
* 2.10.3 - 08.04.2024
  * wrappers.pipw - fixes and improvements.
* 2.10.2 - 08.04.2024
  * wrappers.pipw - initial release.
* 2.10.1 - 07.04.2024
  * archiver - fixes and improvements.
  * wrappers.factw.install - fixes and improvements.
* 2.10.0 - 02.04.2024
  * wrappers.nodejsw - initial release.
  * wrappers.elasticsearchw - fixes and improvements.
  * wrappers.factw.install - fixes and improvements.
  * filesystem - fixes and improvements.
* 2.9.33 - 02.04.2024
  * filesystem - fixes and improvements.
* 2.9.32 - 02.04.2024
  * filesystem - fixes and improvements.
* 2.9.31 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
* 2.9.30 - 01.04.2024
  * wrappers.dockerw.install_docker - fixes and improvements.
* 2.9.29 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
  * wrappers.dockerw.install_docker - fixes and improvements.
* 2.9.28 - 01.04.2024
  * wrappers.dockerw.install_docker - fixes and improvements.
* 2.9.27 - 01.04.2024
  * wrappers.dockerw.install_docker - fixes and improvements.
* 2.9.26 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
* 2.9.25 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
  * wrappers.dockerw.install_docker - fixes and improvements.
  * permissions - fixes and improvements.
* 2.9.24 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
* 2.9.23 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
* 2.9.22 - 01.04.2024
  * wrappers.dockerw.install_docker - fixes and improvements.
* 2.9.21 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
* 2.9.20 - 01.04.2024
  * permissions - fixes and improvements.
* 2.9.19 - 01.04.2024
  * permissions - fixes and improvements.
* 2.9.18 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
  * wrappers.dockerw.install_docker - fixes and improvements.
  * permissions - fixes and improvements.
* 2.9.17 - 01.04.2024
  * wrappers.factw.install - fixes and improvements.
* 2.9.16 - 01.04.2024
  * wrappers.dockerw.install_docker - fixes and improvements.
  * wrappers.factw.install - fixes and improvements.
* 2.9.15 - 31.03.2024
  * wrappers.elasticsearchw - installation and infrastructure scripts.
* 2.9.14 - 21.03.2024
  * mitm - major fixes and improvements in config to work with all parameters.
* 2.9.13 - 20.03.2024
  * some files missing fix.
* 2.9.12 - 20.03.2024
  * filesystem - fixes and improvements.
* 2.9.11 - 18.03.2024
  * filesystem - fixes and improvements.
* 2.9.10 - 18.03.2024
  * wrappers.elasticsearchw.elasticsearchw - fixes and improvements.
  * basics.list_of_dicts - fies and improvements.
  * system_resources - fixes and improvements.
  * filesystem - fixes and improvements.
  * wrappers.psutilw.psutilw - fixes and improvements.
  * file_io.jsons - fixes and improvements.
* 2.9.9 - 04.03.2024
  * 'filesystem' - added 'get_subpaths_between' function.
* 2.9.8 - 28.02.2024
  * 'wrappers.elasticsearchw.elasticsearchw' - fixes and improvements.
* 2.9.7 - 28.02.2024
  * 'wrappers.elasticsearchw.elasticsearchw' - fixes and improvements.
* 2.9.6 - 28.02.2024
  * 'basics.booleans' - added 'convert_string_to_bool' function.
* 2.9.5 - 26.02.2024
  * 'system_resources_monitor' - fixes and improvements.
  * 'basics.classes' - added 'import_file_as_module' function.
* 2.9.4 - 18.02.2024
  * 'wrappers.psutilw.disks' - fixes and improvements.
  * 'basics.numbers' - added 'convert_bytes_to_readable' function.
* 2.9.3 - 15.02.2024
  * 'wrappers.psutilw.disks' - fixes and improvements.
* 2.9.2 - 15.02.2024
  * 'system_resources_monitor' - fixes and improvements.
  * 'system_resources' - fixes and improvements.
* 2.9.1 - 15.02.2024
  * 'system_resources_monitor' - fixes and improvements.
  * 'system_resources' - fixes and improvements.
  * 'wrappers.psutilw.disks' - fixes and improvements.
* 2.9.0 - 13.02.2024
  * 'system_resources_monitor' - initial release.
  * 'system_resources' - fixes and improvements.
* 2.8.1 - 11.02.2024
  * 'mitm' - fixes and improvements.
* 2.8.0 - 11.02.2024
  * 'mitm' - fixes and improvements, 'engines_config' is now a TOML file, dynamic engines loading.
  * 'filesystem' - 'remove_directory' function now has 'force_readonly' argument.
* 2.7.6 - 01.02.2024
  * wrappers.elasticsearchw.queries - improvements.
  * uuids - initial release.
* 2.7.5 - 29.01.2024
  * wrappers.elasticsearchw.queries - bug fixes and improvements.
  * wrappers.elasticsearchw.elasticsearchw - improvements.
  * filesystem - improvements.
* 2.7.4 - 22.01.2024
  * ipaddresses - added 'get_ip_type' function.
  * wrappers.elasticsearchw - improvements.
* 2.7.3 - 08.01.2024
  * wrappers.factw.fact_extractor - added new functionality.
* 2.7.2 - 08.01.2024
  * wrappers.dockerw.dockerw - added new functionality.
  * wrappers.factw.fact_extractor - added new functionality.
* 2.7.1 - 08.01.2024
  * python_file_patcher - added new data class.
  * wrappers.dockerw.dockerw - added new functionality.
* 2.7.0 - 08.01.2024
  * wrappers.elasticsearchw - initial release.
  * basics.lists - added 'get_the_most_frequent_element_from_list' function.
  * console_output - added 'capture_console_output_without_outputting' function.
  * basics.dicts - added 'convert_tuples_to_lists' function.
  * file_io.jsons - added 'is_dict_json_serializable' function.
* 2.6.13 - 23.12.2023
  * archiver.search_in_archive - bug fix.
* 2.6.12 - 23.12.2023
  * archiver - fixes and improvements.
  * basics.classes - bug fix.
* 2.6.11 - 23.12.2023
  * permissions - fixes and improvements.
* 2.6.10 - 23.12.2023
  * wrappers.factw - fixes and improvements.
* 2.6.9 - 23.12.2023
  * wrappers.factw - fixes and improvements.
  * archiver - fixes and improvements.
* 2.6.8 - 17.12.2023
  * wrappers.factw.install - fixes and improvements.
* 2.6.7 - 12.12.2023
  * wrappers.dockerw.dockerw - fixes and improvements.
* 2.6.6 - 12.12.2023
  * wrappers.dockerw.dockerw - fixes and improvements.
* 2.6.5 - 12.12.2023
  * wrappers.dockerw.dockerw - initial release.
* 2.6.4 - 12.12.2023
  * filesystem - fixes and improvements.
* 2.6.3 - 11.12.2023
  * wrappers.factw.install - fixes and improvements.
* 2.6.2 - 11.12.2023
  * python_file_patcher - initial release.
  * permissions - added 'set_executable_permission' function.
  * filesystem - added 'get_directory_paths_from_directory' function.
  * wrappers - added 'ubuntu_terminal' module.
  * wrappers - added 'astw' module.
  * wrappers.factw - added 'install' module.
  * basics - added 'enumerations' module.
  * basics.multiprocesses - added several classes.
  * basics.classes - added 'get_attributes' function.
* 2.6.1 - 29.11.2023
  * 'filesystem' - minor api changes.
* 2.6.0 - 28.11.2023
  * 'basic.multiprocesses' - added 'MultiProcessorRecursive' class.
  * 'system_resources' - initial release.
  * Overall fixes and improvements.
* 2.5.16 - 23.11.2023
  * 'file_io.file_io' - fixes and improvements.
* 2.5.15 - 23.11.2023
  * 'permissions' - added 'temporary_regular_permissions' function.
* 2.5.14 - 23.11.2023
  * 'file_io.file_io' - added 'find_and_replace_in_file' function.
* 2.5.13 - 21.11.2023
  * 'wrappers.githubw' - moved from 'github_wrapper'.
  * 'web' - fixes and improvements.
  * 'archiver' - fixes and improvements.
  * 'filesystem' - fixes and improvements.
* 2.5.12 - 19.11.1023
  * 'wrappers.wslw' - fixes and improvements.
* 2.5.11 - 19.11.1023
  * 'wrappers.wslw' - fixes and improvements.
* 2.5.10 - 19.11.1023
  * 'wrappers.wslw' - fixes and improvements.
* 2.5.9 - 19.11.1023
  * 'wrappers.wslw' - fixes and improvements.
* 2.5.8 - 19.11.1023
  * 'wrappers.wslw' - fixes and improvements.
* 2.5.7 - 19.11.1023
  * 'wrappers.wslw' - fixes and improvements.
* 2.5.6 - 19.11.1023
  * 'wrappers.wslw' - initial version.
* 2.5.5 - 16.11.1023
  * 'wrappers.dockerw' - fixes and improvements.
* 2.5.4 - 16.11.1023
  * 'wrappers.dockerw' - initial version.
* 2.5.3 - 16.11.1023
  * 'factw.fact_extractor' - bugfixes.
* 2.5.2 - 16.11.1023
  * 'process' - bugfixes.
  * added 'install_psycopg2_ubuntu.sh' script to 'addons\a_setup_scripts' folder.
* 2.5.1 - 16.11.1023
  * 'process' - bugfixes.
* 2.5.0 - 16.11.1023
  * 'process' - added functionality.
  * 'wrappers.configparserw' - added functionality and fixes.
  * 'wrappers.factw.fact_extractor' - added functionality.
  * 'filesystem' - added functionality.
  * 'config_init' - added functionality.
  * 'file_io.docxs' - added functionality.
  * 'file_io.tomls' - added functionality.
* 2.4.3 - 29.10.2023
  * Fixes and new functionality in 'factw' and 'psycopgw'.
* 2.4.2 - 29.10.2023
  * Added 'wrappers.psycopgw' module.
* 2.4.1 - 26.10.2023
  * Fixes and new functionality in 'factw'.
* 2.4.0 - 25.10.2023
  * New functionality in 'factw'.
  * New functionality in 'certificates'.
  * New functionality in 'cryptographyw'.
* 2.3.11 - 23.10.2023
  * Fixes and improvements in 'print_api'.
* 2.3.10 - 23.10.2023
  * Fixes and improvements in 'factw'.
* 2.3.9 - 23.10.2023
  * Fixes and improvements in 'factw'.
* 2.3.8 - 23.10.2023
  * Fixes and improvements in 'factw'.
* 2.3.7 - 23.10.2023
  * Fixes in 'factw' and 'filesystem'.
* 2.3.6 - 23.10.2023
  * Global fixes in several modules.
* 2.3.5 - 22.10.2023
  * Fixes in 'wrappers.playwrightw'.
* 2.3.4 - 22.10.2023
  * Fixes and new functions in 'wrappers.factw'.
  * Global fixes in several modules.
* 2.3.3 - 19.10.2023
  * Fixes in 'wrappers.factw' functions.
* 2.3.2 - 17.10.2023
  * Added more 'wrappers.factw' functions.
* 2.3.1 - 16.10.2023
  * Fixed prerequisites on linux.
* 2.3.0 - 12.10.2023
  * Added 'mitm.statistic_analyzer' module.
  * Numerous fixes and new functions in modules.
* 2.2.9 - 03.10.2023
  * Added functions to 'file_io.csvs' module.
  * Added functions to 'filesystem' module.
  * Added functionality to 'wrappers.loggingw.reading' module.
* 2.2.8 - 02.10.2023
  * Numerous fixes in several modules.
* 2.2.7 - 28.09.2023
  * Fix in 'dns' module.
* 2.2.6 - 28.09.2023
  * Added a function to resolve DNS name to IP address to 'dns' module.
* 2.2.5 - 27.09.2023
  * Fixes in 'wrappers.playwrightw' module.
* 2.2.4 - 12.09.2023
  * Added 'wrappers.loggingw.reading' module to read rotated logs.
  * Added to 'basics.strings' several new pattern matching functions.
* 2.2.3 - 11.09.2023
  * Bugfixes in DiffCheck.
* 2.2.2 - 11.09.2023
  * Added aggregation function to DiffCheck.
* 2.2.1 - 10.09.2023
  * Bugfixes in ProcessPoller logic.
* 2.2.0 - 10.09.2023
  * Created DLL for ProcessPoller that fetches Process Name and Command Line of a PID. Now loads by default to the poller.
* 2.1.8 - 06.09.2023
  * 'etw.dns_trace' - fixes in ProcessPoller.
* 2.1.7 - 05.09.2023
  * 'etw.dns_trace' - fixes in ProcessPoller.
  * 'basics.strings' - added 'is_numeric_only' function.
  * 'basics' - added 'multiprocesses' module.
* 2.1.6 - 05.09.2023
  * pywintrace - added instructions how to install the WHL file.
* 2.1.5 - 05.09.2023
  * 'etw.dns_trace' - changed cycles in ProcessPoller.
  * pywintrace - added latest WHL from GitHub Releases.
* 2.1.4 - 03.09.2023
  * 'socketw' - fixed bug in tls / non-tls connection handling.
* 2.1.3 - 31.08.2023
  * 'etw.dns_trace' - added more cycles to ProcessPoller.
* 2.1.2 - 31.08.2023
  * 'mitm.import_config' - bugfix.
* 2.1.1 - 31.08.2023
  * Overall fixes and improvements.
  * 'monitor.change_monitor' - Undergone major improvements in scalability and features added.
* 2.1.0 - 30.08.2023
  * Overall fixes and improvements.
  * 'mitm' and 'socketw' undergone massive improvements, now support TLS / Non-TLS connections on the same port.
* 2.0.0 - 28.08.2023
  * Overall fixes and improvements.
  * 'wrappers.playwrightw' - added 'scenarios' module, which is responsible for full scenario execution of playwright.
  * Added 'monitor.change_monitor' module. Checks for changes in input objects. Types of objects are predefined.
  * 'diff_check' - Changed functionality of the module. Some functionality moved to 'change_monitor' module.
* 1.9.1 - 20.07.2023
  * Overall fixes and improvements.
  * 'mitm.engines.create_module_template' - Improvements in engines_directory code.
* 1.9.0 - 20.07.2023
  * New features in 'mitm' and 'socketw' modules. Now extensions of downloaded certificate can be removed through config.ini.
* 1.8.9 - 19.07.2023
  * Changed the way pyopenssl x509 object converted to cryptography x509 certificate.
* 1.8.8 - 18.07.2023
  * 'wrappers.socketw.socket_wrapper' - Added an option to remove certificate extensions through OID. Including, features in 'cryptographyw' and 'pyopensslw'.
* 1.8.7 - 17.07.2023
  * 'wrappers.socketw.socket_wrapper' - fixed 'create_overwrite_default_server_certificate_ca_signed' exception.
* 1.8.6 - 17.07.2023
  * 'mitm.initialize_mitm_server' - added general exception for error logging.
* 1.8.5 - 13.07.2023
  * 'wrappers.cryptographyw' - added 'copy_extensions_from_old_cert_to_new_cert' function.
* 1.8.4 - 10.07.2023
  * 'mitm.initialize_mitm_server' - changed minimum python requirement to 3.11.
  * 'wrappers.socketw.accepter' - Added generic exceptions for accept and statistics creation.
* 1.8.3 - 10.07.2023
  * 'DiffChecker' - Fixed ValueException on empty string of 'check_object'.
* 1.8.2 - 10.07.2023
  * 'mitm.engines.create_module_template' - Updated 'working_directory' check method to '__file__'.
* 1.8.1 - 10.07.2023
  * 'DiffChecker' - Added exception on empty 'check_object'.
* 1.8.0 - 10.07.2023
  * 'wrappers.loggingw.loggers' - added 'set_propagation' function.
  * 'wrappers.loggingw' - added propagation to false from root logger on 'add_stream_handler' and 'add_timedfilehandler_with_queuehandler' functions.
* 1.7.8 - 20.04.2023
  * 'wrappers.playwrightw' - light changes in the wrapper initialization.
* 1.7.7 - 18.04.2023
  * 'wrappers.pyopensslw' - added 'convert_certificate_to_string' function.
* 1.7.6 - 18.04.2023
  * 'ssh_remote' - added check for NAT VM config.
  * 'queues' - added NonBlockingQueue class.
  * 'print_api' - added 'message' convert to string.
  * 'ip_addresses' - added function to check if string is an IP address.
  * 'wrappers':
    * 'cryptographyw' - added.
    * 'pyopensslw' - added.
    * 'socketw' - rewritten most of the API.
    * 'certauthw' - many functions changed and added.
  * 'mitm' - bug fixes and optimization.
* 1.7.5 - 15.04.2023
  * 'speech_recognition' - more additions to conversion dictionaries.
  * 'speech_recognition.get_text_from_wav' - Added known exception types to docstrings.
  * 'wrappers.configparserw' - added unicode key argument to all functions.
  * 'wrappers.playwrightw.base' - added 'get_url' and 'click_force_locator' functions.
  * 'wrappers.playwrightw' - added 'mouse.py' module.
* 1.7.4 - 12.04.2023
  * 'basics.strings' - added 'is_alphanumeric_only' function.
  * 'speech_recognition' - more additions to conversion dictionaries.
  * 'speech_recognition.change_words_to_characters_and_numbers' - optimized behavior to case-insensitive input.
  * 'basics.strings.replace_words_with_values_from_dict' - added 'case_insensitive' key argument and optimized function.
  * 'basics.lists.replace_elements_with_values_from_dict' - added 'contains' and 'case_insensitive' key arguments and optimized function.
* 1.7.3 - 12.04.2023
 * 'speech_recognition' - more additions to conversion dictionaries.
* 1.7.2 - 11.04.2023
 * 'sound' - moved initialization function from thread to beginning of the 'start()' method.
* 1.7.1 - 11.04.2023
  * Fixes in 'project.toml' file.
  * Added 'pyautogui' library to dependencies.
* 1.7.0 - 11.04.2023
  * 'basics.lists' - added 'replace_elements_with_values_from_dict' function.
  * 'speech_recognize' - added 'change_words_to_characters_and_numbers' function.
  * 'basics.strings' - added 'replace_words_with_values_from_dict' function.
  * Moved all conversion dicts from 'basics.strings' to 'speech_recognize'.
  * 'timer.Timer' - added 'restart()' method.
  * 'web.download_with_urllib' - renamed to 'web.download'.
  * 'wrappers.playwrightw' - added wrapper for Microsoft Playwright.
  * 'sound' - Fixed Error 0x800401f0.
  * 'wrappers.loggingw' - added 'encoding' argument to all FileHandler creation functions.
* 1.6.9 - 09.04.2023
  * 'wrappers.numpyw.check_if_array_is_empty' - renamed to 'wrappers.numpyw.is_array_empty'.
  * 'basics.numbers.is_divisible' - added.
  * 'basics.strings' - numerous string conversion dicts were added.
* 1.6.8 - 05.04.2023
  * 'check_admin' reference fix in mitm.
* 1.6.7 - 05.04.2023
  * 'permissions.check_admin' - renamed to 'permissions.is_admin' and function rewritten to use ctypes under Windows.
  * 'wrappers.pywin32.wmi_win32process' - added.
  * 'wrappers.psutilw.ProcessPollerPool' - moved to 'process_poller.ProcessPollerPool'.
  * 'process_poller.ProcessPollerPool' - added 'polling_method' argument to include 'pywin32' WMI Win32_Process polling.
  * Added 'pywin32' library to dependencies.
* 1.6.6 - 02.04.2023
  * Moved 'traceback_oneline' function from 'logger_custom' to 'get_as_string' in 'basics.tracebacks'.
  * Removed traceback helper methods from 'logger_custom' module.
  * 'logger_custom' - moved to 'wrappers.loggingw'. Overall functionality was rewritten and split into numerous helper modules. The result is easier manipulation of the 'logging.Logger' object.
  * 'print_api' - removed 'traceback_oneline_string' key argument, added 'oneline' and 'oneline_end' key arguments.
  * Added 'python-bidi', 'dnslib', 'dnspython' libraries to dependencies.
* 1.6.5 - 02.04.2023
  * Added 'basics.list_to_dicts.is_value_exist_in_key' function.
* 1.6.4 - 02.04.2023
  * Renamed 'process_wrapper_curl.py' to '_process_wrapper_curl.py'
  * Renamed 'process_wrapper_tar.py' to '_process_wrapper_tar.py'
  * 'tempfiles' - converted some functions to private.
  * 'print_api.print_status' - added functionality for empty 'final_state' parameter.
  * Created 'sound.StereoMixRecorder' class for enhanced recording capabilities.
  * Added some python libraries as dependencies to be installed automatically.
* 1.6.3 - 31.03.2023
  * Fixed API references in modules added in 1.6.2.
* 1.6.2 - 31.03.2023
  * Added 'wrappers.numpyw' module.
  * Added 'wrappers.ffmpegw' module.
  * Added 'speech_recognize' module.
  * Added 'console_output' module.
  * Added 'appointment_management' module.
  * Added 'question_answer_engine' module.
  * Added 'print_status' function to 'print_api' module
* 1.6.1 - 31.03.2023
  * Added 'sound' module.
* 1.6.0 - 30.03.2023
  * csvs, jsons, file_io - moved to 'file_io' folder.
  * argparse_template, exceptions, guids, list_of_dicts, threads - moved to 'basic' folder.
  * 'update_checker.UpdateChecker' renamed to 'diff_check.DiffChecker' and moved to 'diff_check' folder.
  * 'diff_check.check_file_hash' renamed to 'diff_check.check_hash_file'.
  * 'web.check_is_status_ok' renamed to 'web.is_status_ok'.
  * 'hashing.file_hash' renamed to 'hashing.hash_file'.
  * Added used 'USER_AGENTS' dict to 'web'. This will not include ALL User Agents, but the ones I use.
  * Added 'get_page_bytes' function to 'web'.
  * Added 'hash_bytes' function to 'hashing'.
  * Added 'hash_url' function to 'hashing'.
  * Added 'get_list_of_directories_in_file_path' function to 'filesystem'.
  * Added 'contains_letter' function to 'strings'.
  * Added 'check_url' function to 'diff_check.DiffChecker'.
  * 'diff_check.DiffChecker.check_hash_file' - now generates input file name if not specified.
  * 'diff_check.handle_input_file' - now returns queried object and general string output message in dict as well.
  * 'clones.certauth' - styling fixes and mutable default argument fixes.
* 1.5.1 - 28.03.2023
  * Initial release
