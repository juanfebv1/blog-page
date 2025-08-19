from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

def generate_paginated_response(response, data):
        return Response({
        'prevPage' : response.get_previous_link(),
        'nextPage' : response.get_next_link(),
        'currentPage' : response.page.number,
        'pages' : response.page.paginator.num_pages,
        'count' : response.page.paginator.count,
        'results' : data
        })

class CustomPagination(PageNumberPagination):
    page_size_query_param = 'page_size'
    def get_paginated_response(self, data):
        return generate_paginated_response(self, data)


class PostPagination(CustomPagination):
    page_size = 10

class LikePagination(CustomPagination):
    page_size = 15

class CommentPagination(CustomPagination):
     page_size = 5