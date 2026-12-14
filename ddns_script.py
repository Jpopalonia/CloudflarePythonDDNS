import os
from CloudFlare import CloudFlare

# pull current record from api
client = CloudFlare(token = os.environ.get("CLOUDFLARE_API_TOKEN"))

page = client.api_list()


# pull current ip address

# compare

# if changed, update

# sleep?