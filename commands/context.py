from cli.registry import command_registry
from core.logging.logger_instance import logger

@command_registry.register(
    "create-var",
    help_text="Crea una nueva variable de contexto",
    has_file=True
)
def create_var(args):
    # ContextOptions.create_variable(args.file)
    logger.info("Ejecutando update_var...")
    

@command_registry.register(
    "update-var",
    help_text="Actualiza una variable de contexto",
    has_file=True
)
def update_var(args):
    # ContextOptions.update_variable(args.file)
    logger.info("Ejecutando update_var...")


@command_registry.register(
    "delete-var",
    help_text="Elimina una variable de contexto",
    has_file=True
)
def delete_var(args):
    # ContextOptions.delete_variable(args.file)
    logger.info("Ejecutando delete_var...")

