import pandas as pd

# Load the CSV file (ensure the file path is correct)
df = pd.read_csv("CloudWatch_Traffic_Web_Attack.csv")

# Show basic info
print("=== Data Overview ===")
print(df.info())
print()
print(df.head())

# Count total suspicious events
print("\n=== Suspicious Events Count ===")
print(f"Total Events: {len(df)}")

# Top 5 source IPs with most suspicious connections
print("\n=== Top 5 Suspicious Source IPs ===")
print(df['src_ip'].value_counts().head(5))

# Top 5 countries involved
print("\n=== Top 5 Countries by Event Count ===")
print(df['src_ip_country_code'].value_counts().head(5))

# Time range of the attacks
print("\n=== Time Range of Events ===")
print(f"From: {df['creation_time'].min()} To: {df['end_time'].max()}")

# Sum of bytes_in and bytes_out
total_bytes_in = df['bytes_in'].sum()
total_bytes_out = df['bytes_out'].sum()
print(f"\nTotal bytes_in: {total_bytes_in}")
print(f"Total bytes_out: {total_bytes_out}")

# Group by protocol
print("\n=== Events by Protocol ===")
print(df['protocol'].value_counts())

# Group by observation_name (e.g., Adversary Infrastructure Interaction)
print("\n=== Events by Observation Name ===")
print(df['observation_name'].value_counts())

# Save summary to CSV
summary = {
    "total_events": [len(df)],
    "top_src_ips": [df['src_ip'].value_counts().head(5).to_dict()],
    "top_countries": [df['src_ip_country_code'].value_counts().head(5).to_dict()],
    "total_bytes_in": [total_bytes_in],
    "total_bytes_out": [total_bytes_out]
}
summary_df = pd.DataFrame(summary)
summary_df.to_csv("suspicious_traffic_summary.csv", index=False)
print("\nSummary exported to suspicious_traffic_summary.csv")