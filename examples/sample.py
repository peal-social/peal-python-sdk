from peal_social import Peal

client = Peal(
    token="YOUR_TOKEN",
)
client.analytics.list_account_metrics(
    connection_id="connectionId",
    cursor="cursor",
    limit="limit",
    platform="platform",
    profile_id="profileId",
)
