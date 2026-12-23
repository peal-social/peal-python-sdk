# Peal Python Library

[![fern shield](https://img.shields.io/badge/%F0%9F%8C%BF-Built%20with%20Fern-brightgreen)](https://buildwithfern.com?utm_source=github&utm_medium=github&utm_campaign=readme&utm_source=Peal%2FPython)
[![pypi](https://img.shields.io/pypi/v/peal-social)](https://pypi.python.org/pypi/peal-social)

Official Apache-2.0 SDK for **Peal** — the open-source social media scheduling (LinkedIn, X, Instagram, Facebook, TikTok, YouTube, Threads, Bluesky) and Meta/Google Ads control plane for teams and AI agents.

Set `PEAL_API_KEY` in your environment (or pass `token` to the client constructor), and point `baseUrl` / `base_url` at your own instance when self-hosting.


## Table of Contents

- [Documentation](#documentation)
- [Installation](#installation)
- [Reference](#reference)
- [Read Your Own Writes](#read-your-own-writes)
- [Verify Webhooks](#verify-webhooks)
- [Ad Changes Need A Person](#ad-changes-need-a-person)
- [Use A SelfHosted Server](#use-a-selfhosted-server)
- [Usage](#usage)
- [Environments](#environments)
- [Async Client](#async-client)
- [Exception Handling](#exception-handling)
- [Streaming](#streaming)
- [Advanced](#advanced)
  - [Access Raw Response Data](#access-raw-response-data)
  - [Retries](#retries)
  - [Timeouts](#timeouts)
  - [Custom Client](#custom-client)
- [Contributing](#contributing)

## Documentation

API reference documentation is available [here](https://peal.social/docs/sdk-and-api).

## Installation

```sh
pip install peal-social
```

## Reference

A full reference for this library is available [here](./reference.md).

## Read your own writes

Every write returns a receipt. Pass its `stream` and `version` to a read to be sure the result includes that write:

```python
receipt = client.posts.create(input=post)

view = client.posts.get(
    "ws_northstar",
    stream=receipt.stream,
    version=receipt.version,
)
```


## Verify webhooks

Check that a request came from Peal before you use it. Pass the raw body, before any JSON parsing:

```python
event = client.webhooks.construct_event(
    request.get_data(as_text=True),
    request.headers,
    os.environ["PEAL_WEBHOOK_SECRET"],
)
```

It raises `PealWebhookVerificationError` if the signature is wrong or the request is more than five minutes old.


## Ad changes need a person

An API key can propose an ad change with `client.ads.propose_change`. Approving, rejecting and rolling back need a signed-in person, so those calls fail with a `403` for an API key.


## Use a self-hosted server

Set `PEAL_BASE_URL`, or pass the address:

```python
client = Peal(base_url="https://peal.example.com")
```


## Usage

Instantiate and use the client with the following:

```python
from peal_social import Peal

client = Peal(
    token="<token>",
)

client.posts.create(
    command_id="cmd_create_post_q4_launch",
    consistency="strong",
    input={
        "idempotency_key": "release_2026_12_15",
        "parts": [
            {
                "media_ids": [
                    "med_img_03"
                ],
                "text": "Our winter blend is back."
            }
        ],
        "post_id": "post_q4_launch",
        "targets": [
            {
                "platform": "linkedin",
                "social_account_id": "conn_li_northstar",
                "target_id": "tgt_li_01"
            },
            {
                "platform": "x",
                "social_account_id": "conn_x_northstar",
                "target_id": "tgt_x_01"
            },
            {
                "platform": "bluesky",
                "social_account_id": "conn_bsky_northstar",
                "target_id": "tgt_bsky_01"
            }
        ],
        "title": "Peal V2 Launch Announcement",
        "workspace_id": "ws_northstar"
    },
)
```

## Environments

This SDK allows you to configure different environments for API requests.

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    environment=PealEnvironment.PRODUCTION,
)
```

## Async Client

The SDK also exports an `async` client so that you can make non-blocking calls to our API. Note that if you are constructing an Async httpx client class to pass into this client, use `httpx.AsyncClient()` instead of `httpx.Client()` (e.g. for the `httpx_client` parameter of this client).

```python
import asyncio

from peal_social import AsyncPeal

client = AsyncPeal(
    token="<token>",
)


async def main() -> None:
    await client.posts.create(
        command_id="cmd_create_post_q4_launch",
        consistency="strong",
        input={
            "idempotency_key": "release_2026_12_15",
            "parts": [
                {
                    "media_ids": [
                        "med_img_03"
                    ],
                    "text": "Our winter blend is back."
                }
            ],
            "post_id": "post_q4_launch",
            "targets": [
                {
                    "platform": "linkedin",
                    "social_account_id": "conn_li_northstar",
                    "target_id": "tgt_li_01"
                },
                {
                    "platform": "x",
                    "social_account_id": "conn_x_northstar",
                    "target_id": "tgt_x_01"
                },
                {
                    "platform": "bluesky",
                    "social_account_id": "conn_bsky_northstar",
                    "target_id": "tgt_bsky_01"
                }
            ],
            "title": "Peal V2 Launch Announcement",
            "workspace_id": "ws_northstar"
        },
    )


asyncio.run(main())
```

## Exception Handling

When the API returns a non-success status code (4xx or 5xx response), a subclass of the following error
will be thrown.

```python
from peal_social.core.api_error import ApiError

try:
    client.posts.create(...)
except ApiError as e:
    print(e.status_code)
    print(e.body)
```

## Streaming

The SDK supports streaming responses, as well, the response will be a generator that you can loop over.

```python
from peal_social import Peal

client = Peal(
    token="<token>",
)

client.ads.watch(
    key="key",
)
```

## Advanced

### Access Raw Response Data

The SDK provides access to raw response data, including headers, through the `.with_raw_response` property.
The `.with_raw_response` property returns a "raw" client that can be used to access the `.headers` and `.data` attributes.

```python
from peal_social import Peal

client = Peal(...)
response = client.posts.with_raw_response.create(...)
print(response.headers)  # access the response headers
print(response.status_code)  # access the response status code
print(response.data)  # access the underlying object
```

### Retries

The SDK is instrumented with automatic retries with exponential backoff. A request will be retried as long
as the request is deemed retryable and the number of retry attempts has not grown larger than the configured
retry limit (default: 2).

A request is deemed retryable when any of the following HTTP status codes is returned:
- [408](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/408) (Timeout)
- [409](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/409) (Conflict)
- [429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429) (Too Many Requests)
- [5XX](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#server_error_responses) (All server errors, including 500)

Use the `max_retries` request option to configure this behavior.

```python
client.posts.create(..., request_options={
    "max_retries": 1
})
```

### Timeouts

The SDK defaults to a 60 second timeout. You can configure this with a timeout option at the client or request level.

```python
from peal_social import Peal

client = Peal(..., timeout=20.0)

# Override timeout for a specific method
client.posts.create(..., request_options={
    "timeout": 1
})
```

### Custom Client

You can override the `httpx` client to customize it for your use-case. Some common use-cases include support for proxies
and transports.

```python
import httpx
from peal_social import Peal

client = Peal(
    ...,
    httpx_client=httpx.Client(
        proxy="http://my.test.proxy.example.com",
        transport=httpx.HTTPTransport(local_address="0.0.0.0"),
    ),
)
```

## Contributing

While we value open-source contributions to this SDK, this library is generated programmatically.
Additions made directly to this library would have to be moved over to our generation code,
otherwise they would be overwritten upon the next generated release. Feel free to open a PR as
a proof of concept, but know that we will not be able to merge it as-is. We suggest opening
an issue first to discuss with us!

On the other hand, contributions to the README are always very welcome!
