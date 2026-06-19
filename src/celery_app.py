app.conf.update(
    worker_log_format="[%(asctime)s] %(levelname)s %(processName)s/%(task_name)s %(message)s",
    worker_redirect_stdouts=True,
)
