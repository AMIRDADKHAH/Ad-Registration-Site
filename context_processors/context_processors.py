from ad_app.models import Category



def categories(request):
    categories_list = Category.objects.filter(parent__isnull=True)
    
    
    sub_categories_list = []

    for category in categories_list:
        sub_lists = Category.objects.filter(parent=category.id)
        dict_sub = {}
        dict_sub["id"] = category.id
        dict_sub["list"] = sub_lists
        sub_categories_list.append(dict_sub)
   
   
    return {
        "categories": categories_list,
        "subcategories": sub_categories_list,
    }