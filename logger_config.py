import logging


application_logger = logging.getLogger(
    "application_logger"
)

exception_logger = logging.getLogger(
    "exception_logger"
)


application_logger.setLevel(
    logging.INFO
)

exception_logger.setLevel(
    logging.ERROR
)


application_handler = logging.FileHandler(
    "application.log"
)

exception_handler = logging.FileHandler(
    "exception.log"
)


formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)


application_handler.setFormatter(
    formatter
)

exception_handler.setFormatter(
    formatter
)


application_logger.addHandler(
    application_handler
)

exception_logger.addHandler(
    exception_handler
)