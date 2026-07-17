from ingestion.uploader import upload_dataset_by_date


def upload_dataset_task(dataset, ds, **context):
    """
    Upload one dataset for one execution date.
    """

    print(f"Uploading dataset: {dataset} for date: {ds}")

    results = upload_dataset_by_date(
        dataset=dataset,
        date=ds,
        run_id=context["run_id"],
    )

    return [r.__dict__ for r in results]
