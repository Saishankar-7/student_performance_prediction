import sys
from logger import logger

def handle_exception(exc_type, error_details):
    """Format exception details into a readable error message."""
    _, _, exc_tb = error_details.exc_info()
    error_message = f"Error occurred in script: {exc_tb.tb_frame.f_code.co_filename} at line number: {exc_tb.tb_lineno} with error message: {str(exc_type)}"
    return error_message

class CustomException(Exception):
    def __init__(self, error_message: str, error_details):
        super().__init__(error_message)
        self.error_message = handle_exception(error_message, error_details)

    def __str__(self):
        return self.error_message
    
if __name__ == "__main__":
    try:
        a = 1 / 0
    except Exception as e:
        logger.error("An error occurred")
        logger.error(str(e))
        try:
            raise CustomException(e, sys)
        except CustomException as ce:
            logger.error(str(ce))
            print(f"❌ {ce}")
