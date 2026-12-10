import os
from dotenv import load_dotenv
from pyramid.config import Configurator


def main(global_config, **settings):
    load_dotenv()
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        settings["sqlalchemy.url"] = database_url

    with Configurator(settings=settings) as config:
        config.include('pyramid_jinja2')
        config.include('.models')
        config.include('.routes')
        config.scan('.views')
    return config.make_wsgi_app()
