from collections import OrderedDict

from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class PaginationWithCurrentPage(PageNumberPagination):
    page_size: int = 10
    page_size_query_param: str = "page_size"
    max_page_size: int = 100
    page_query_param: str = "page"

    def get_paginated_response(self, data: list) -> Response:
        """
        Return a paginated response with additional metadata:
        - current page number
        - total number of pages
        - number of items on the current page

        Args:
            data (list): The serialized data for the current page.

        Returns:
            Response: A DRF Response object containing pagination info and results.
        """

        return Response(
            OrderedDict(
                [
                    ("count", self.page.paginator.count),
                    ("next", self.get_next_link()),
                    ("previous", self.get_previous_link()),
                    ("current_page", self.page.number),
                    ("total_pages", self.page.paginator.num_pages),
                    ("page_size", len(data)),
                    ("results", data),
                ]
            )
        )

    def get_paginated_response_schema(self, schema: list) -> dict:
        """
        Return OpenAPI schema description for the paginated response.

        Args:
            schema (list): The schema of items in the 'results' field.

        Returns:
            dict: JSON schema representing the pagination structure.
        """

        return {
            "type": "object",
            "properties": {
                "count": {"type": "integer"},
                "next": {"type": "string", "nullable": True},
                "previous": {"type": "string", "nullable": True},
                "current_page": {"type": "integer"},
                "total_pages": {"type": "integer"},
                "page_size": {"type": "integer"},
                "results": schema,
            },
        }
