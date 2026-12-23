from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.analytics.list_account_metrics(
    connection_id="connectionId",
    cursor="cursor",
    limit="limit",
    platform="platform",
    profile_id="profileId",
)
