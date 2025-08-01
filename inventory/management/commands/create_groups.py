from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from inventory.models import Product

class Command(BaseCommand):
    help = 'Creates the default groups and assigns permissions'

    def handle(self, *args, **options):
        # Create groups
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        cashier_group, _ = Group.objects.get_or_create(name='Cashier')
        warehouse_group, _ = Group.objects.get_or_create(name='Warehouse')

        # Get product content type
        product_content_type = ContentType.objects.get_for_model(Product)

        # Get product permissions
        add_product_perm = Permission.objects.get(
            codename='add_product',
            content_type=product_content_type
        )
        change_product_perm = Permission.objects.get(
            codename='change_product',
            content_type=product_content_type
        )
        delete_product_perm = Permission.objects.get(
            codename='delete_product',
            content_type=product_content_type
        )
        view_product_perm = Permission.objects.get(
            codename='view_product',
            content_type=product_content_type
        )

        # Assign permissions to groups
        # Admin: CRUD
        admin_group.permissions.add(
            add_product_perm,
            change_product_perm,
            delete_product_perm,
            view_product_perm
        )

        # Cashier: CRU
        cashier_group.permissions.add(
            add_product_perm,
            change_product_perm,
            view_product_perm
        )

        # Warehouse: R
        warehouse_group.permissions.add(view_product_perm)

        self.stdout.write(self.style.SUCCESS('Successfully created groups and assigned permissions'))
