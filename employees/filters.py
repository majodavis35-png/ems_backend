def filter_employees(queryset, params):
    """Filter by dynamic data fields through query params like ?Name=Alice&Age=30"""
    for key, value in params.items():
        if key in ['page', 'page_size', 'ordering', 'search']:
            continue

        queryset = queryset.filter(data__has_key=key).filter(data__icontains={key: value})
    return queryset
