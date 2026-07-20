# Access Log Summary Report

An Apache-style access log is located at `/app/access.log`. Parse it and write a
JSON summary to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the total number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses. The client
  IP is the first whitespace-separated field of each line.
- `top_path` (string): the request path that appears most often across all
  requests (the path is the second token inside the quoted request, e.g.
  `/index.html` in `"GET /index.html HTTP/1.1"`).

## Success criteria

1. `/app/report.json` contains `total_requests` equal to the number of request
   lines in `/app/access.log`.
2. `/app/report.json` contains `unique_ips` equal to the number of distinct
   client IP addresses in the log.
3. `/app/report.json` contains `top_path` equal to the most-requested path in
   the log.
