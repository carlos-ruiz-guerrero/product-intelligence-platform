from src.data.loader import load_data


def main():
    df = load_data()

    print("\n" + "=" * 60)
    print("DATASET OVERVIEW")
    print("=" * 60)

    print(f"\nRows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumns:")
    for col in df.columns:
        print(f" - {col}")

    print("\n" + "=" * 60)
    print("MISSING VALUES")
    print("=" * 60)

    print(df.isnull().sum())

    print("\n" + "=" * 60)
    print("CATEGORIES")
    print("=" * 60)

    print(df["Category Label"].value_counts())

    print("\n" + "=" * 60)
    print("MERCHANTS")
    print("=" * 60)

    print(
        f"Unique merchants: "
        f"{df['Merchant ID'].nunique():,}"
    )

    print("\n" + "=" * 60)
    print("CLUSTERS")
    print("=" * 60)

    print(
        f"Unique clusters: "
        f"{df['Cluster ID'].nunique():,}"
    )

    cluster_sizes = (
        df.groupby("Cluster ID")
        .size()
        .describe()
    )

    print("\nCluster Size Statistics")
    print(cluster_sizes)

    print("\n" + "=" * 60)
    print("PRODUCT TITLE LENGTH")
    print("=" * 60)

    df["title_length"] = (
        df["Product Title"]
        .astype(str)
        .str.len()
    )

    print(df["title_length"].describe())


if __name__ == "__main__":
    main()