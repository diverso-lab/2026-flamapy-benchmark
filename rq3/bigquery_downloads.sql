-- PyPI download history of the flamapy packages from the public BigQuery dataset
-- `bigquery-public-data.pypi.file_downloads` (full history, per installer and version; the
-- PyPI Stats API only keeps 180 days). Run in the BigQuery console with any Google Cloud project;
-- both queries restrict the timestamp partitions and select few columns, which keeps the scanned
-- bytes small enough for the free tier (check the estimate the console shows before running).
-- Export each result as CSV into rq3/ and run rq3/downloads_heatmap.py --bigquery.

-- 1. Monthly downloads per package, without mirrors (same filter as PyPI Stats "without_mirrors").
SELECT
  DATE_TRUNC(DATE(timestamp), MONTH) AS month,
  file.project AS package,
  COUNT(*) AS downloads
FROM `bigquery-public-data.pypi.file_downloads`
WHERE file.project IN ('flamapy', 'flamapy-fw', 'flamapy-fm', 'flamapy-sat', 'flamapy-bdd', 'flamapy-z3', 'flamapy-rest')
  AND DATE(timestamp) BETWEEN '2022-07-01' AND CURRENT_DATE()
  AND details.installer.name != 'bandersnatch'
GROUP BY month, package
ORDER BY month, package;

-- 2. The November-December peaks of 2024 and 2025: installer, Python version, operating system
--    and package version, to tell course or CI bursts from individual installs.
SELECT
  DATE_TRUNC(DATE(timestamp), MONTH) AS month,
  details.installer.name AS installer,
  REGEXP_EXTRACT(details.python, r'^(\d+\.\d+)') AS python_minor,
  details.system.name AS os,
  file.version AS version,
  COUNT(*) AS downloads
FROM `bigquery-public-data.pypi.file_downloads`
WHERE file.project = 'flamapy'
  AND (DATE(timestamp) BETWEEN '2024-11-01' AND '2025-01-31'
       OR DATE(timestamp) BETWEEN '2025-11-01' AND '2026-01-31')
  AND details.installer.name != 'bandersnatch'
GROUP BY month, installer, python_minor, os, version
HAVING downloads > 100
ORDER BY month, downloads DESC;
