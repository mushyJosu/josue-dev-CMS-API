from strawberry.fastapi import GraphQLRouter
from graphql_schema import schema

# /graphql se protege al montarlo en main.py
graphql_app = GraphQLRouter(schema)
