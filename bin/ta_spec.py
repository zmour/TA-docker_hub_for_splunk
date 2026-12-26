"""API description of this add-on, read by ta_core."""
ADDON = "TA-docker_hub_for_splunk"
ROOT = "ta_docker_hub_for_splunk"
STREAMS = {'docker_hub_audit': {'sourcetype': 'dockerhub:audit',
                      'spec': {'url': '{url}/v2/auditlogs/{organization}',
                               'headers': {'Authorization': 'Bearer {token}'},
                               'records': 'logs',
                               'time': 'timestamp',
                               'order': 'desc',
                               'start': ('from', 'iso'),
                               'end': ('to', 'iso'),
                               'page': {'type': 'page',
                                        'param': 'page',
                                        'size_param': 'page_size',
                                        'size': 100},
                               'token': {'url': '{url}/v2/auth/token',
                                         'json': {'identifier': '{organization}', 'secret': '{api_token}'},
                                         'field': 'access_token',
                                         'ttl': 480}}}}
