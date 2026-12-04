# One process keeps the login and code-check counters in one shared cache; threads serve requests while Judge0 runs.
workers = 1
threads = 4
timeout = 120
