"""
Configuration Module

Handles loading the filepath and credentials of the user's database.

Provides the Configurator dataclass, which contains:
- file_path: The path where the dataset is located locally
- database: the name of the host
- password: the password of the host

Usage:
    from config.py import Configurator()
"""
from dataclasses import dataclass
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv('config.env')


@dataclass
class Configurator:
    filepath: Path = None
    database: str = None
    password: str = None

    def __post_init__(self):
        file_path = os.environ.get('FILE_PATH')
        if file_path:
            self.filepath = Path(file_path)
        self.database = os.environ.get('DB_NAME')
        self.password = os.environ.get('DB_PASSWORD')
