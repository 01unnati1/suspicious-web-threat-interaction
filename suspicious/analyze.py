from utils import load_data

def main():
    df = load_data()
    print("=== Suspicious Web Threat Summary ===\n")
    print(f"Total events: {len(df)}")
    print(f"Time range: {df['creation_time'].min()} to {df['end_time'].max()}")
    print("\nTop 10 Source IPs:")
    print(df['src_ip'].value_counts().head(10), "\n")
    print("Top 5 Source Countries:")
    print(df['src_ip_country_code'].value_counts().head(5), "\n")
    print("Top 5 Destination IPs:")
    print(df['dst_ip'].value_counts().head(5), "\n")
    print("Top 5 Protocols:")
    print(df['protocol'].value_counts().head(5), "\n")
    print("Observation Names:")
    print(df['observation_name'].value_counts(), "\n")
    print("Detection Types:")
    print(df['detection_types'].value_counts(), "\n")

    print(f"Total inbound bytes: {df['bytes_in'].sum():,}")
    print(f"Total outbound bytes: {df['bytes_out'].sum():,}")

    # Save a summary CSV
    summary = {
        "total_events": [len(df)],
        "top_src_ips": [df['src_ip'].value_counts().head(10).to_dict()],
        "top_countries": [df['src_ip_country_code'].value_counts().head(5).to_dict()],
        "top_dst_ips": [df['dst_ip'].value_counts().head(5).to_dict()],
        "top_protocols": [df['protocol'].value_counts().head(5).to_dict()],
        "top_obs": [df['observation_name'].value_counts().to_dict()],
        "top_detection_types": [df['detection_types'].value_counts().to_dict()],
        "total_bytes_in": [int(df['bytes_in'].sum())],
        "total_bytes_out": [int(df['bytes_out'].sum())],
        "time_range": [f"{df['creation_time'].min()} to {df['end_time'].max()}"]
    }
    import pandas as pd
    pd.DataFrame(summary).to_csv("threat_summary.csv", index=False)
    print("\nSummary saved to threat_summary.csv.")

if __name__ == "__main__":
    main()