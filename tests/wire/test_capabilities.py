from .conftest import get_client, verify_request_count


def test_capabilities_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "capabilities.get.0"
    client = get_client(test_id)
    client.capabilities.get()
    verify_request_count(test_id, "GET", "/v1/capabilities", None, 1)
