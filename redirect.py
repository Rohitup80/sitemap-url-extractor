import requests
import csv
import urllib3

# --- CONFIG ---
INPUT_CSV = "oldurl2.csv"            # your input CSV
URL_COLUMN = "Old URL"               # column name that contains old URLs
OUTPUT_CSV = "redirects_result.csv"  # output CSV
TIMEOUT = 10

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; LiveHindustan-Redirect-Check/1.0)"
}

# suppress warnings because we use verify=False [web:43][web:67]
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def main():
    with open(INPUT_CSV, newline="", encoding="utf-8") as f_in, \
         open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f_out:

        reader = csv.DictReader(f_in)
        fieldnames = ["old_url", "final_url", "final_status_code"]
        writer = csv.DictWriter(f_out, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            old_url = row.get(URL_COLUMN, "").strip()
            if not old_url:
                continue

            try:
                # follow redirects; ignore SSL verification due to self-signed cert [web:43][web:67]
                resp = requests.get(
                    old_url,
                    headers=HEADERS,
                    timeout=TIMEOUT,
                    allow_redirects=True,
                    verify=False
                )

                final_url = resp.url          # final destination after redirects [web:12][web:29][web:43]
                status = resp.status_code

                writer.writerow({
                    "old_url": old_url,
                    "final_url": final_url,
                    "final_status_code": status
                })
                print(f"{old_url}  ->  {status}  ->  {final_url}")

            except Exception as e:
                writer.writerow({
                    "old_url": old_url,
                    "final_url": f"ERROR: {e}",
                    "final_status_code": ""
                })
                print(f"{old_url}  ->  ERROR: {e}")


if __name__ == "__main__":
    main()
