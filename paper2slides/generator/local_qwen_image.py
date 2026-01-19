_gpu_manager = None

def get_gpu_manager():
    global _gpu_manager
    if _gpu_manager is None:
        initialize_gpu_manager()
    return _gpu_manager
