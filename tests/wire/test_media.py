import pytest
from .conftest import get_client, verify_request_count

from peal_social import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from peal_social.core.jsonable_encoder import jsonable_encoder


def test_media_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "media.delete.0"
    client = get_client(test_id)
    client.media.delete(
        input={"media_id": "mediaId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/DeleteMediaAsset", None, 1)


def test_media_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "media.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.media.delete(
            input={"media_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DeleteMediaAsset", None, 1)


def test_media_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "media.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.media.delete(
            input={"media_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DeleteMediaAsset", None, 1)


def test_media_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "media.delete.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.media.delete(
            input={"media_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DeleteMediaAsset", None, 1)


def test_media_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "media.delete.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.media.delete(
            input={"media_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DeleteMediaAsset", None, 1)


def test_media_mark_ready() -> None:
    """Test markReady endpoint with WireMock"""
    test_id = "media.mark_ready.0"
    client = get_client(test_id)
    client.media.mark_ready(
        input={
            "byte_size": 1,
            "duration_ms": None,
            "height": None,
            "media_id": "mediaId",
            "sha256": "sha256",
            "width": None,
            "workspace_id": "workspaceId",
        },
    )
    verify_request_count(test_id, "POST", "/v1/MarkMediaReady", None, 1)


def test_media_mark_ready_throws_unauthorized_error() -> None:
    """Test markReady endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "media.mark_ready.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.media.mark_ready(
            input={
                "byte_size": 1,
                "duration_ms": None,
                "height": None,
                "media_id": "x",
                "sha256": "x",
                "width": None,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/MarkMediaReady", None, 1)


def test_media_mark_ready_throws_forbidden_error() -> None:
    """Test markReady endpoint error response (ForbiddenError) with WireMock"""
    test_id = "media.mark_ready.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.media.mark_ready(
            input={
                "byte_size": 1,
                "duration_ms": None,
                "height": None,
                "media_id": "x",
                "sha256": "x",
                "width": None,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/MarkMediaReady", None, 1)


def test_media_mark_ready_throws_unprocessable_entity_error() -> None:
    """Test markReady endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "media.mark_ready.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.media.mark_ready(
            input={
                "byte_size": 1,
                "duration_ms": None,
                "height": None,
                "media_id": "x",
                "sha256": "x",
                "width": None,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/MarkMediaReady", None, 1)


def test_media_mark_ready_throws_service_unavailable_error() -> None:
    """Test markReady endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "media.mark_ready.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.media.mark_ready(
            input={
                "byte_size": 1,
                "duration_ms": None,
                "height": None,
                "media_id": "x",
                "sha256": "x",
                "width": None,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/MarkMediaReady", None, 1)


def test_media_from_url() -> None:
    """Test fromUrl endpoint with WireMock"""
    test_id = "media.from_url.0"
    client = get_client(test_id)
    client.media.from_url(
        file_name="fileName",
        source_url="sourceUrl",
    )
    verify_request_count(test_id, "POST", "/v1/media/from-url", None, 1)


def test_media_from_url_throws_bad_request_error() -> None:
    """Test fromUrl endpoint error response (BadRequestError) with WireMock"""
    test_id = "media.from_url.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.media.from_url(
            file_name="x",
            source_url="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/from-url", None, 1)


def test_media_from_url_throws_unauthorized_error() -> None:
    """Test fromUrl endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "media.from_url.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.media.from_url(
            file_name="x",
            source_url="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/from-url", None, 1)


def test_media_from_url_throws_forbidden_error() -> None:
    """Test fromUrl endpoint error response (ForbiddenError) with WireMock"""
    test_id = "media.from_url.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.media.from_url(
            file_name="x",
            source_url="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/from-url", None, 1)


def test_media_from_url_throws_not_found_error() -> None:
    """Test fromUrl endpoint error response (NotFoundError) with WireMock"""
    test_id = "media.from_url.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.media.from_url(
            file_name="x",
            source_url="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/media/from-url", None, 1)


def test_media_from_url_throws_conflict_error() -> None:
    """Test fromUrl endpoint error response (ConflictError) with WireMock"""
    test_id = "media.from_url.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.media.from_url(
            file_name="x",
            source_url="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/from-url", None, 1)


def test_media_from_url_throws_service_unavailable_error() -> None:
    """Test fromUrl endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "media.from_url.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.media.from_url(
            file_name="x",
            source_url="x",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/from-url", None, 1)


def test_media_initiate_upload() -> None:
    """Test initiateUpload endpoint with WireMock"""
    test_id = "media.initiate_upload.0"
    client = get_client(test_id)
    client.media.initiate_upload(
        byte_size=1,
        file_name="fileName",
        mime_type="image/gif",
    )
    verify_request_count(test_id, "POST", "/v1/media/uploads", None, 1)


def test_media_initiate_upload_throws_bad_request_error() -> None:
    """Test initiateUpload endpoint error response (BadRequestError) with WireMock"""
    test_id = "media.initiate_upload.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.media.initiate_upload(
            byte_size=1,
            file_name="x",
            mime_type="image/gif",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads", None, 1)


def test_media_initiate_upload_throws_unauthorized_error() -> None:
    """Test initiateUpload endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "media.initiate_upload.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.media.initiate_upload(
            byte_size=1,
            file_name="x",
            mime_type="image/gif",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads", None, 1)


def test_media_initiate_upload_throws_forbidden_error() -> None:
    """Test initiateUpload endpoint error response (ForbiddenError) with WireMock"""
    test_id = "media.initiate_upload.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.media.initiate_upload(
            byte_size=1,
            file_name="x",
            mime_type="image/gif",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads", None, 1)


def test_media_initiate_upload_throws_not_found_error() -> None:
    """Test initiateUpload endpoint error response (NotFoundError) with WireMock"""
    test_id = "media.initiate_upload.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.media.initiate_upload(
            byte_size=1,
            file_name="x",
            mime_type="image/gif",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/media/uploads", None, 1)


def test_media_initiate_upload_throws_conflict_error() -> None:
    """Test initiateUpload endpoint error response (ConflictError) with WireMock"""
    test_id = "media.initiate_upload.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.media.initiate_upload(
            byte_size=1,
            file_name="x",
            mime_type="image/gif",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads", None, 1)


def test_media_initiate_upload_throws_service_unavailable_error() -> None:
    """Test initiateUpload endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "media.initiate_upload.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.media.initiate_upload(
            byte_size=1,
            file_name="x",
            mime_type="image/gif",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads", None, 1)


def test_media_abort_upload() -> None:
    """Test abortUpload endpoint with WireMock"""
    test_id = "media.abort_upload.0"
    client = get_client(test_id)
    client.media.abort_upload(
        media_id="mediaId",
    )
    verify_request_count(test_id, "DELETE", "/v1/media/uploads/mediaId", None, 1)


def test_media_abort_upload_throws_bad_request_error() -> None:
    """Test abortUpload endpoint error response (BadRequestError) with WireMock"""
    test_id = "media.abort_upload.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.media.abort_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/v1/media/uploads/mediaId", None, 1)


def test_media_abort_upload_throws_unauthorized_error() -> None:
    """Test abortUpload endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "media.abort_upload.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.media.abort_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/v1/media/uploads/mediaId", None, 1)


def test_media_abort_upload_throws_forbidden_error() -> None:
    """Test abortUpload endpoint error response (ForbiddenError) with WireMock"""
    test_id = "media.abort_upload.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.media.abort_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/v1/media/uploads/mediaId", None, 1)


def test_media_abort_upload_throws_not_found_error() -> None:
    """Test abortUpload endpoint error response (NotFoundError) with WireMock"""
    test_id = "media.abort_upload.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.media.abort_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "DELETE", "/v1/media/uploads/mediaId", None, 1)


def test_media_abort_upload_throws_conflict_error() -> None:
    """Test abortUpload endpoint error response (ConflictError) with WireMock"""
    test_id = "media.abort_upload.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.media.abort_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/v1/media/uploads/mediaId", None, 1)


def test_media_abort_upload_throws_service_unavailable_error() -> None:
    """Test abortUpload endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "media.abort_upload.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.media.abort_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/v1/media/uploads/mediaId", None, 1)


def test_media_complete_upload() -> None:
    """Test completeUpload endpoint with WireMock"""
    test_id = "media.complete_upload.0"
    client = get_client(test_id)
    client.media.complete_upload(
        media_id="mediaId",
    )
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/complete", None, 1)


def test_media_complete_upload_throws_bad_request_error() -> None:
    """Test completeUpload endpoint error response (BadRequestError) with WireMock"""
    test_id = "media.complete_upload.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.media.complete_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/complete", None, 1)


def test_media_complete_upload_throws_unauthorized_error() -> None:
    """Test completeUpload endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "media.complete_upload.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.media.complete_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/complete", None, 1)


def test_media_complete_upload_throws_forbidden_error() -> None:
    """Test completeUpload endpoint error response (ForbiddenError) with WireMock"""
    test_id = "media.complete_upload.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.media.complete_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/complete", None, 1)


def test_media_complete_upload_throws_not_found_error() -> None:
    """Test completeUpload endpoint error response (NotFoundError) with WireMock"""
    test_id = "media.complete_upload.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.media.complete_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/complete", None, 1)


def test_media_complete_upload_throws_conflict_error() -> None:
    """Test completeUpload endpoint error response (ConflictError) with WireMock"""
    test_id = "media.complete_upload.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.media.complete_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/complete", None, 1)


def test_media_complete_upload_throws_service_unavailable_error() -> None:
    """Test completeUpload endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "media.complete_upload.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.media.complete_upload(
            media_id="mediaId",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/complete", None, 1)


def test_media_resign_upload_parts() -> None:
    """Test resignUploadParts endpoint with WireMock"""
    test_id = "media.resign_upload_parts.0"
    client = get_client(test_id)
    client.media.resign_upload_parts(
        media_id="mediaId",
        part_numbers=[1],
    )
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/parts/resign", None, 1)


def test_media_resign_upload_parts_throws_bad_request_error() -> None:
    """Test resignUploadParts endpoint error response (BadRequestError) with WireMock"""
    test_id = "media.resign_upload_parts.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.media.resign_upload_parts(
            media_id="mediaId",
            part_numbers=[1, 1],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/parts/resign", None, 1)


def test_media_resign_upload_parts_throws_unauthorized_error() -> None:
    """Test resignUploadParts endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "media.resign_upload_parts.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.media.resign_upload_parts(
            media_id="mediaId",
            part_numbers=[1, 1],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/parts/resign", None, 1)


def test_media_resign_upload_parts_throws_forbidden_error() -> None:
    """Test resignUploadParts endpoint error response (ForbiddenError) with WireMock"""
    test_id = "media.resign_upload_parts.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.media.resign_upload_parts(
            media_id="mediaId",
            part_numbers=[1, 1],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/parts/resign", None, 1)


def test_media_resign_upload_parts_throws_not_found_error() -> None:
    """Test resignUploadParts endpoint error response (NotFoundError) with WireMock"""
    test_id = "media.resign_upload_parts.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.media.resign_upload_parts(
            media_id="mediaId",
            part_numbers=[1, 1],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/parts/resign", None, 1)


def test_media_resign_upload_parts_throws_conflict_error() -> None:
    """Test resignUploadParts endpoint error response (ConflictError) with WireMock"""
    test_id = "media.resign_upload_parts.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.media.resign_upload_parts(
            media_id="mediaId",
            part_numbers=[1, 1],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/parts/resign", None, 1)


def test_media_resign_upload_parts_throws_service_unavailable_error() -> None:
    """Test resignUploadParts endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "media.resign_upload_parts.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.media.resign_upload_parts(
            media_id="mediaId",
            part_numbers=[1, 1],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/media/uploads/mediaId/parts/resign", None, 1)


def test_media_reserve_upload() -> None:
    """Test reserveUpload endpoint with WireMock"""
    test_id = "media.reserve_upload.0"
    client = get_client(test_id)
    client.media.reserve_upload(
        command_id="cmd_reserve_media_01",
        input={
            "byte_size": 28400000,
            "content_type": "video/mp4",
            "file_name": "warehouse-reel-v3-original.mp4",
            "media_id": "med_reel_q4",
            "storage_key": "workspaces/ws_northstar/media/med_reel_q4/warehouse-reel-v3-original.mp4",
            "workspace_id": "ws_northstar",
        },
    )
    verify_request_count(test_id, "POST", "/v1/ReserveMediaUpload", None, 1)


def test_media_reserve_upload_throws_unauthorized_error() -> None:
    """Test reserveUpload endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "media.reserve_upload.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.media.reserve_upload(
            input={
                "byte_size": 1,
                "content_type": "image/gif",
                "file_name": "x",
                "media_id": "x",
                "storage_key": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReserveMediaUpload", None, 1)


def test_media_reserve_upload_throws_forbidden_error() -> None:
    """Test reserveUpload endpoint error response (ForbiddenError) with WireMock"""
    test_id = "media.reserve_upload.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.media.reserve_upload(
            input={
                "byte_size": 1,
                "content_type": "image/gif",
                "file_name": "x",
                "media_id": "x",
                "storage_key": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReserveMediaUpload", None, 1)


def test_media_reserve_upload_throws_unprocessable_entity_error() -> None:
    """Test reserveUpload endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "media.reserve_upload.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.media.reserve_upload(
            input={
                "byte_size": 1,
                "content_type": "image/gif",
                "file_name": "x",
                "media_id": "x",
                "storage_key": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReserveMediaUpload", None, 1)


def test_media_reserve_upload_throws_service_unavailable_error() -> None:
    """Test reserveUpload endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "media.reserve_upload.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.media.reserve_upload(
            input={
                "byte_size": 1,
                "content_type": "image/gif",
                "file_name": "x",
                "media_id": "x",
                "storage_key": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReserveMediaUpload", None, 1)
