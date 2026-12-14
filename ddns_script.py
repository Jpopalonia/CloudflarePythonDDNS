import os
from CloudFlare import CloudFlare

client = CloudFlare(
    api_token=os.environ.get("CLOUDFLARE_API_TOKEN"),  # This is the default and can be omitted
)

record_response = client.dns.records.edit(
    dns_record_id="023e105f4ecef8ad9ca31a8372d0c353",
    zone_id="023e105f4ecef8ad9ca31a8372d0c353",
    name="example.com",
    ttl=3600,
    type="A",
)

print(record_response)