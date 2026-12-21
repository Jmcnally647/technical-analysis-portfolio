
"""Tests for application logging configuration."""

import logging
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src"),
)

from weather_reporting.logger_config import (  # pyright: ignore[reportMissingImports]
    LOGGER_NAME,
    configure_logger,
)


class TestLoggerConfiguration(unittest.TestCase):

    def close_logger_handlers(self):
        """Close and remove handlers before temporary files are deleted."""
        logger = logging.getLogger(LOGGER_NAME)

        for handler in logger.handlers[:]:
            handler.close()
            logger.removeHandler(handler)

    def tearDown(self):
        self.close_logger_handlers()

    def test_creates_log_directory(self):
        with TemporaryDirectory() as temporary_directory:
            try:
                log_directory = Path(temporary_directory) / "logs"

                configure_logger(log_directory)

                self.assertTrue(log_directory.exists())
                self.assertTrue(log_directory.is_dir())
            finally:
                self.close_logger_handlers()

    def test_creates_file_and_console_handlers(self):
        with TemporaryDirectory() as temporary_directory:
            try:
                logger = configure_logger(temporary_directory)

                handler_types = {
                    type(handler).__name__
                    for handler in logger.handlers
                }

                self.assertIn("RotatingFileHandler", handler_types)
                self.assertIn("StreamHandler", handler_types)
            finally:
                self.close_logger_handlers()

    def test_writes_messages_to_log_file(self):
        with TemporaryDirectory() as temporary_directory:
            try:
                logger = configure_logger(temporary_directory)

                logger.info("Weather reporting test message.")

                for handler in logger.handlers:
                    handler.flush()

                log_files = list(
                    Path(temporary_directory).glob("*.log")
                )

                self.assertEqual(len(log_files), 1)

                log_content = log_files[0].read_text(
                    encoding="utf-8"
                )

                self.assertIn(
                    "Weather reporting test message.",
                    log_content,
                )
            finally:
                self.close_logger_handlers()

    def test_reconfiguration_does_not_duplicate_handlers(self):
        with TemporaryDirectory() as temporary_directory:
            try:
                logger = configure_logger(temporary_directory)
                initial_handler_count = len(logger.handlers)

                configure_logger(temporary_directory)

                self.assertEqual(
                    len(logger.handlers),
                    initial_handler_count,
                )

                self.assertEqual(initial_handler_count, 2)
            finally:
                self.close_logger_handlers()

    def test_logger_does_not_propagate_messages(self):
        with TemporaryDirectory() as temporary_directory:
            try:
                logger = configure_logger(temporary_directory)

                self.assertFalse(logger.propagate)
            finally:
                self.close_logger_handlers()


if __name__ == "__main__":
    unittest.main()
