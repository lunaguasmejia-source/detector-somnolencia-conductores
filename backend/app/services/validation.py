ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_BYTES = 5 * 1024 * 1024  # 5 MB


class ImageValidationError(Exception):
    """Error de validación con el código HTTP que le corresponde."""

    def _init_(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super()._init_(message)


def validate_image(content_type: str | None, data: bytes) -> None:
    if not data:
        raise ImageValidationError(400, "El archivo está vacío")
    if content_type not in ALLOWED_TYPES:
        raise ImageValidationError(
            415, "Formato no soportado. Envía una imagen JPG, PNG o WEBP"
        )
    if len(data) > MAX_BYTES:
        raise ImageValidationError(413, "La imagen supera el máximo de 5 MB")