from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User, Group, Permission
from .models import Product

class ProductModelTest(TestCase):
    def test_product_creation(self):
        product = Product.objects.create(
            name="Test Product",
            description="Test Description",
            price=10.00,
            quantity=5
        )
        self.assertEqual(product.name, "Test Product")

class ProductViewTest(TestCase):
    def setUp(self):
        # Create users
        self.admin_user = User.objects.create_user(username='admin', password='password')
        self.cashier_user = User.objects.create_user(username='cashier', password='password')
        self.warehouse_user = User.objects.create_user(username='warehouse', password='password')

        # Create groups
        self.admin_group = Group.objects.create(name='Admin')
        self.cashier_group = Group.objects.create(name='Cashier')
        self.warehouse_group = Group.objects.create(name='Warehouse')

        # Get permissions
        add_perm = Permission.objects.get(codename='add_product')
        change_perm = Permission.objects.get(codename='change_product')
        delete_perm = Permission.objects.get(codename='delete_product')
        view_perm = Permission.objects.get(codename='view_product')

        # Assign permissions to groups
        self.admin_group.permissions.add(add_perm, change_perm, delete_perm, view_perm)
        self.cashier_group.permissions.add(add_perm, change_perm, view_perm)
        self.warehouse_group.permissions.add(view_perm)

        # Assign users to groups
        self.admin_user.groups.add(self.admin_group)
        self.cashier_user.groups.add(self.cashier_group)
        self.warehouse_user.groups.add(self.warehouse_group)

        # Create a product
        self.product = Product.objects.create(name='Test Product', price=10, quantity=5)

    def test_product_list_view(self):
        # Admin
        self.client.login(username='admin', password='password')
        response = self.client.get(reverse('inventory:product_list'))
        self.assertEqual(response.status_code, 200)

        # Cashier
        self.client.login(username='cashier', password='password')
        response = self.client.get(reverse('inventory:product_list'))
        self.assertEqual(response.status_code, 200)

        # Warehouse
        self.client.login(username='warehouse', password='password')
        response = self.client.get(reverse('inventory:product_list'))
        self.assertEqual(response.status_code, 200)

    def test_product_create_view(self):
        # Admin
        self.client.login(username='admin', password='password')
        response = self.client.get(reverse('inventory:product_create'))
        self.assertEqual(response.status_code, 200)

        # Cashier
        self.client.login(username='cashier', password='password')
        response = self.client.get(reverse('inventory:product_create'))
        self.assertEqual(response.status_code, 200)

        # Warehouse
        self.client.login(username='warehouse', password='password')
        response = self.client.get(reverse('inventory:product_create'))
        self.assertEqual(response.status_code, 403) # Forbidden
