import os
import yaml
import logging
from typing import List, Optional

def discover_plugins(plugins_root: str = 'plugins', log_level: Optional[int] = logging.INFO) -> List[str]:
    """
    Возвращает список модулей, которые включены в манифестах для загрузки.
    Логирует процесс проверки плагинов.

    :param plugins_root: папка с плагинами
    :param log_level: уровень логов (по умолчанию INFO)
    :return: список модулей в формате 'plugins.plugin_name.file_name'
    """
    logger = logging.getLogger("plugin_loader")
    if not logger.hasHandlers():
        handler = logging.StreamHandler()
        formatter = logging.Formatter("[%(levelname)s] %(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    logger.setLevel(log_level)

    plugins: List[str] = []

    for plugin_name in os.listdir(plugins_root):
        plugin_dir = os.path.join(plugins_root, plugin_name)
        if not os.path.isdir(plugin_dir):
            continue

        manifest_path = os.path.join(plugin_dir, "manifest.yml")
        if not os.path.exists(manifest_path):
            logger.warning(f"Плагин '{plugin_name}' пропущен: manifest.yml не найден")
            continue

        with open(manifest_path, "r", encoding="utf-8") as f:
            manifest = yaml.safe_load(f) or {}

        if not manifest.get("enabled", False):
            logger.info(f"Плагин '{plugin_name}' отключен в manifest.yml")
            continue

        for file_name in manifest.get("files", []):
            plugin_path = f"plugins.{plugin_name}.{file_name}"
            plugins.append(plugin_path)
            logger.info(f"Плагин '{plugin_name}' файл '{file_name}' включен для загрузки")

    return plugins
