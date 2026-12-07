def post_worker_init(worker):
    from diopscan.predict import load_models

    load_models()
