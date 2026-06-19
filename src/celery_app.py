from celery.signals import worker_process_init


@worker_process_init.connect
def init_worker(**kwargs):
    from src.metrics import start_metrics_server
    import os
    # 워커별로 다른 포트
    port = 9090 + (os.getpid() % 1000)
    start_metrics_server(port)
