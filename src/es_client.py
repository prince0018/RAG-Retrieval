from elasticsearch import Elasticsearch

# returns an Elasticsearch client connected to a local ES node.

def get_es_client():
    return Elasticsearch("http://localhost:9200")