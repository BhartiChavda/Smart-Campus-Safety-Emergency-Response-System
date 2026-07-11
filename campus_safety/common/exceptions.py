from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)

def custom_exception_handler(exc, context):
    # Call DRF's default exception handler first to get the standard error response
    response = exception_handler(exc, context)

    if response is not None:
        custom_data = {
            'status': 'error',
            'message': 'An error occurred during request processing',
            'errors': response.data
        }
        
        if response.status_code == 400:
            custom_data['message'] = 'Validation failed'
        elif response.status_code == 401:
            custom_data['message'] = 'Authentication required or invalid token'
        elif response.status_code == 403:
            custom_data['message'] = 'Permission denied'
        elif response.status_code == 404:
            custom_data['message'] = 'Resource not found'
        
        response.data = custom_data
    else:
        # Log unhandled exceptions
        logger.exception("Unhandled server exception: %s", str(exc))
        response = Response(
            {
                'status': 'error',
                'message': 'Internal Server Error',
                'errors': {'non_field_errors': [str(exc)]}
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
    return response
