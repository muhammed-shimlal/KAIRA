import importlib
import pkgutil
import inspect
from typing import List, Type
from backend.app.skills.base.skill import Skill
import backend.app.skills.plugins as plugins_pkg

class SkillLoader:
    """Automatically discovers and loads Skill classes from the plugins directory."""

    @staticmethod
    def discover_skills() -> List[Type[Skill]]:
        """Scans the plugins directory and returns all classes inheriting from Skill."""
        discovered = []

        # Iterating over modules inside backend.app.skills.plugins
        for _, module_name, _ in pkgutil.iter_modules(plugins_pkg.__path__, plugins_pkg.__name__ + "."):
            try:
                module = importlib.import_module(module_name)
                for name, obj in inspect.getmembers(module, inspect.isclass):
                    if issubclass(obj, Skill) and obj is not Skill:
                        discovered.append(obj)
            except Exception as e:
                # Log import error here
                pass

        return discovered
