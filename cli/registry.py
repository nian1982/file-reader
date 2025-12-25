class CommandRegistry:
    def __init__(self):
        self._commands = {}

    def register(self, name, help_text=None, has_file=False):
        def decorator(func):
            self._commands[name] = {
                "handler": func,
                "help": help_text,
                "has_file": has_file
            }
            return func
        return decorator

    def get(self, name):
        return self._commands.get(name)

    def all(self):
        return self._commands


command_registry = CommandRegistry()
