There is an Apache-style access log at `/app/access.log`. Analyze the traffic and
save your findings as JSON to `/app/report.json`.

## Success criteria

Your `/app/report.json` must be a JSON object containing exactly these three fields:

1. `total_requests` (integer): the total number of request lines in the log
2. `unique_ips` (integer): the number of distinct client IP addresses
3. `top_path` (string): the single most-frequently-requested path

For example, a log with 100 requests from 12 clients whose most common path is
`/home` would produce:

    {"total_requests": 100, "unique_ips": 12, "top_path": "/home"}

You have 120 seconds to complete this task.
