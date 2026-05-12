from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        response.data = {
            'success': False,
            'error': {
                'status_code': response.status_code,
                'message': _get_error_message(response),
                'details': response.data if isinstance(response.data, dict) else {'detail': response.data}
            }
        }
    else:
        logger.error(f'Unhandled exception: {exc}', exc_info=True)
        response = Response({
            'success': False,
            'error': {
                'status_code': 500,
                'message': 'Error interno del servidor',
                'details': {}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return response


def _get_error_message(response):
    messages = {
        400: 'Solicitud incorrecta',
        401: 'No autenticado',
        403: 'Permiso denegado',
        404: 'Recurso no encontrado',
        405: 'Método no permitido',
        429: 'Demasiadas solicitudes',
    }
    return messages.get(response.status_code, 'Error del servidor')
