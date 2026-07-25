import importlib

config = None

CONFIG_MAP = {
    "dev": "config.dev_config",
    "sit": "config.sit_config",
    "uat": "config.uat_config",
    "prod": "config.prod_config",
}


def init_config(env):
    global config

    env = env.lower()

    if env not in CONFIG_MAP:
        raise Exception(f"Environment '{env}' is not supported.")

    module = importlib.import_module(CONFIG_MAP[env])

    config = module.config