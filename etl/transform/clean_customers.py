import polars as pl


def clean_customers(raw_data):
    df = pl.DataFrame(raw_data)

    cleaned = (
        df
        .with_columns([
            # Convert email to lowercase
            pl.col("email").str.to_lowercase(),

            # Convert Unix timestamp (seconds) to milliseconds
            (pl.col("created") * 1000)
            .cast(pl.Int64)
            .cast(pl.Datetime("ms"))
            .alias("created_at")
        ])
        .select([
            pl.col("id").alias("customer_id"),
            pl.lit("stripe").alias("source"),
            "name",
            "email",
            "created_at"
        ])
    )

    return cleaned