from utils import load_data
import matplotlib.pyplot as plt

def plot_events_over_time(df):
    df_time = df.copy()
    df_time['hour'] = df_time['creation_time'].dt.floor('H')
    ct = df_time.groupby('hour').size()
    plt.figure(figsize=(12, 4))
    ct.plot(kind='line', marker='o')
    plt.title('Suspicious Events Over Time')
    plt.ylabel('Event Count')
    plt.xlabel('Hour')
    plt.tight_layout()
    plt.show()

def plot_top_ips(df):
    top_ips = df['src_ip'].value_counts().head(10)
    plt.figure(figsize=(12, 4))
    top_ips.plot(kind='bar')
    plt.title('Top 10 Suspicious Source IPs')
    plt.ylabel('Event Count')
    plt.xlabel('Source IP')
    plt.tight_layout()
    plt.show()

def plot_top_countries(df):
    top_countries = df['src_ip_country_code'].value_counts().head(5)
    plt.figure(figsize=(7, 4))
    top_countries.plot(kind='bar', color='orange')
    plt.title('Top 5 Source Countries')
    plt.ylabel('Event Count')
    plt.xlabel('Country Code')
    plt.tight_layout()
    plt.show()

def main():
    df = load_data()
    plot_events_over_time(df)
    plot_top_ips(df)
    plot_top_countries(df)

if __name__ == "__main__":
    main()