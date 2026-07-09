# Log Report Task

An access log file is available at `/app/access.log`. It contains Apache Combined
Log Format entries, one request per line.

Parse the log and write a JSON report to `/app/report.json`.

## Required output format

The file `/app/report.json` must be a single JSON object with exactly these keys:

```json
{
  "total_requests": <integer — total number of log lines>,
  "unique_ips":     <integer — number of distinct client IP addresses>,
  "top_path":       <string  — the URL path with the most requests>
}
```

## Success criteria

1. The file `/app/report.json` exists and is valid JSON.
2. `total_requests` is the correct integer count of all log entries.
3. `unique_ips` is the correct integer count of distinct IP addresses seen.
4. `top_path` is the string URL path that appears most frequently as the
   requested resource (e.g. `"/index.html"`).
