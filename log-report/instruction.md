There is an access log in the working directory. Analyze the traffic and summarize what you find. Save your findings to `report.json` so they can be reviewed.

Success criteria:
1. A file named `report.json` is created in the working directory.
2. The file contains a JSON object with the following keys:
   - `total_requests`: The total number of requests in the access log.
   - `unique_ips`: The number of unique IP addresses (clients) in the log.
   - `top_path`: The most frequently requested path.
