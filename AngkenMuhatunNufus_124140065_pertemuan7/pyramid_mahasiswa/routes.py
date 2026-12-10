def includeme(config):
    config.add_static_view('static', 'static', cache_max_age=3600)
    config.add_route('home', '/')

    # API lama Pertemuan 6 tetap dipertahankan.
    config.add_route('matakuliah_list', '/api/matakuliah', request_method='GET')
    config.add_route('matakuliah_create', '/api/matakuliah', request_method='POST')
    config.add_route('matakuliah_detail', r'/api/matakuliah/{id:\d+}', request_method='GET')
    config.add_route('matakuliah_update', r'/api/matakuliah/{id:\d+}', request_method='PUT')
    config.add_route('matakuliah_delete', r'/api/matakuliah/{id:\d+}', request_method='DELETE')

    # Category
    config.add_route('category_list', '/api/categories', request_method='GET')
    config.add_route('category_create', '/api/categories', request_method='POST')
    config.add_route('category_detail', r'/api/categories/{id:\d+}', request_method='GET')
    config.add_route('category_update', r'/api/categories/{id:\d+}', request_method='PUT')
    config.add_route('category_delete', r'/api/categories/{id:\d+}', request_method='DELETE')

    # Product
    config.add_route('product_list', '/api/products', request_method='GET')
    config.add_route('product_create', '/api/products', request_method='POST')
    config.add_route('product_detail', r'/api/products/{id:\d+}', request_method='GET')
    config.add_route('product_update', r'/api/products/{id:\d+}', request_method='PUT')
    config.add_route('product_delete', r'/api/products/{id:\d+}', request_method='DELETE')
