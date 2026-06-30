A web-server access log in Apache common/combined format is available at /app/access.log. Read the log and write a JSON summary of its traffic to /app/report.json.

/app/report.json must be a single JSON object with exactly these three keys:

- "total_requests" (integer)
- "unique_ips" (integer)
- "top_path" (string)

Your output is correct when all of the following hold:

1. /app/report.json exists and parses as a single JSON object with exactly the three keys above.
2. "total_requests" equals the total number of request entries (non-empty lines) in /app/access.log.
3. "unique_ips" equals the number of distinct client IP addresses, where each line's client IP is its first whitespace-separated field.
4. "top_path" equals the request path (the path token of the HTTP request line, e.g. "/index.html") that occurs most often across all requests.
