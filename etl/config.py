import os

from dynaconf import Dynaconf

current_directory = os.path.dirname(os.path.realpath(__file__))

settings = Dynaconf(
    envvar_prefix="ETL",
    settings_files=[f"{current_directory}/conf/settings.toml"],
    env_switcher="ETL_ENV",
    environments=True
)
