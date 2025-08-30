import flet as ft
import json
import uuid
from datetime import datetime
from typing import Dict, List, Optional, Tuple

# Sample data for demonstration
class SampleData:
    users = [
        {"id": "1", "username": "john_doe", "password": "password123", "full_name": "John Doe", "email": "john@example.com", "phone": "+1234567890"},
        {"id": "2", "username": "jane_smith", "password": "password123", "full_name": "Jane Smith", "email": "jane@example.com", "phone": "+0987654321"}
    ]
    
    properties = [
        {
            "id": "1",
            "title": "Modern Downtown Loft",
            "description": "Beautiful modern loft in the heart of downtown with amazing city views.",
            "price": 120,
            "location": "New York, NY",
            "type": "Apartment",
            "bedrooms": 2,
            "bathrooms": 1,
            "area": 750,
            "amenities": ["WiFi", "Air Conditioning", "Kitchen", "TV", "Washer"],
            "images": [
                "https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80",
                "https://images.unsplash.com/photo-1493663284031-b7e3aaa4c4b1?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80",
                "https://images.unsplash.com/photo-1484154218962-a197022b5858?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80"
            ],
            "host_id": "1",
            "rating": 4.8,
            "reviews": 124
        },
        {
            "id": "2",
            "title": "Beachfront Villa",
            "description": "Stunning beachfront villa with private access to the beach and panoramic ocean views.",
            "price": 350,
            "location": "Miami, FL",
            "type": "Villa",
            "bedrooms": 4,
            "bathrooms": 3,
            "area": 2200,
            "amenities": ["Pool", "WiFi", "Air Conditioning", "Kitchen", "TV", "Washer", "Beach Access"],
            "images": [
                "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80",
                "https://images.unsplash.com/photo-1571896349842-33c89424de2d?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80",
                "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80"
            ],
            "host_id": "2",
            "rating": 4.9,
            "reviews": 87
        },
        {
            "id": "3",
            "title": "Cozy Mountain Cabin",
            "description": "Rustic yet modern cabin nestled in the mountains with breathtaking views and a fireplace.",
            "price": 180,
            "location": "Aspen, CO",
            "type": "Cabin",
            "bedrooms": 3,
            "bathrooms": 2,
            "area": 1200,
            "amenities": ["Fireplace", "WiFi", "Kitchen", "TV", "Mountain View", "Hiking Trails"],
            "images": [
                "https://images.unsplash.com/photo-1449158743715-0a90ebb6d2d8?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80",
                "https://images.unsplash.com/photo-1595877244574-e90ce41ce089?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80",
                "https://images.unsplash.com/photo-1582268611958-ebfd161ef9cf?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1080&q=80"
            ],
            "host_id": "1",
            "rating": 4.7,
            "reviews": 92
        }
    ]

# State management
class AppState:
    def __init__(self):
        self.current_user = None
        self.properties = SampleData.properties
        self.users = SampleData.users
        self.favorites = set()
        self.search_filters = {
            "location": "",
            "price_min": 0,
            "price_max": 1000,
            "type": "Any",
            "bedrooms": 0
        }
    
    def login(self, username, password):
        for user in self.users:
            if user["username"] == username and user["password"] == password:
                self.current_user = user
                return True
        return False
    
    def register(self, username, password, full_name, email, phone):
        # Check if username already exists
        for user in self.users:
            if user["username"] == username:
                return False
        
        # Create new user
        new_user = {
            "id": str(len(self.users) + 1),
            "username": username,
            "password": password,
            "full_name": full_name,
            "email": email,
            "phone": phone
        }
        self.users.append(new_user)
        self.current_user = new_user
        return True
    
    def update_profile(self, full_name, email, phone):
        if self.current_user:
            self.current_user["full_name"] = full_name
            self.current_user["email"] = email
            self.current_user["phone"] = phone
            
            # Update in users list
            for i, user in enumerate(self.users):
                if user["id"] == self.current_user["id"]:
                    self.users[i] = self.current_user
                    break
    
    def get_filtered_properties(self):
        filtered = self.properties
        
        # Apply location filter
        if self.search_filters["location"]:
            filtered = [p for p in filtered if self.search_filters["location"].lower() in p["location"].lower()]
        
        # Apply price filter
        filtered = [p for p in filtered if self.search_filters["price_min"] <= p["price"] <= self.search_filters["price_max"]]
        
        # Apply type filter
        if self.search_filters["type"] != "Any":
            filtered = [p for p in filtered if p["type"] == self.search_filters["type"]]
        
        # Apply bedrooms filter
        if self.search_filters["bedrooms"] > 0:
            filtered = [p for p in filtered if p["bedrooms"] >= self.search_filters["bedrooms"]]
        
        return filtered
    
    def toggle_favorite(self, property_id):
        if property_id in self.favorites:
            self.favorites.remove(property_id)
        else:
            self.favorites.add(property_id)
    
    def is_favorite(self, property_id):
        return property_id in self.favorites

# Main app
class PropertyApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.state = AppState()
        self.page.title = "StayEase - Find Your Perfect Stay"
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.padding = 0
        self.page.fonts = {
            "Poppins": "https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"
        }
        self.page.window.width = 360
        self.page.window.height = 720
        self.page.theme = ft.Theme(font_family="Poppins")
        self.page.on_route_change = self.route_change
        self.page.go("/")
        
        
        
    def route_change(self, e):
        self.page.views.clear()
        
        # Login view
        if self.page.route == "/":
            self.page.views.append(self.login_view())
            self.page.update()
            
        # Register view
        elif self.page.route == "/register":
            self.page.views.append(self.register_view())
            self.page.update()
            
        # Main dashboard
        elif self.page.route == "/dashboard":
            self.page.views.append(self.dashboard_view())
            self.page.update()
            
        # Property details
        elif self.page.route.startswith("/property/"):
            property_id = self.page.route.split("/")[-1]
            self.page.views.append(self.property_detail_view(property_id))
            self.page.update()
            
        # User profile
        elif self.page.route == "/profile":
            self.page.views.append(self.profile_view())
            # Update page
            self.page.update()
    
    def login_view(self):
        username = ft.TextField(label="Username", width=300)
        password = ft.TextField(label="Password", password=True, width=300)
        error_text = ft.Text("", color="red")
        
        def login_click(e):
            if self.state.login(username.value, password.value):
                self.page.go("/dashboard")
            else:
                error_text.value = "Invalid username or password"
                self.page.update()
        
        return ft.View(
            "/",
            [
                ft.AppBar(title=ft.Text("StayEase"), bgcolor=ft.Colors.BLUE),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text("Welcome to StayEase", size=24, weight=ft.FontWeight.BOLD),
                            ft.Text("Sign in to continue", size=16, color=ft.Colors.GREY),
                            ft.Container(height=20),
                            username,
                            password,
                            error_text,
                            ft.ElevatedButton("Login", on_click=login_click, width=300),
                            ft.TextButton("Don't have an account? Register here", on_click=lambda e: self.page.go("/register"))
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    alignment=ft.alignment.center,
                    expand=True
                )
            ]
        )
    
    def register_view(self):
        username = ft.TextField(label="Username", width=300)
        password = ft.TextField(label="Password", password=True, width=300)
        full_name = ft.TextField(label="Full Name", width=300)
        email = ft.TextField(label="Email", width=300)
        phone = ft.TextField(label="Phone", width=300)
        error_text = ft.Text("", color="red")
        
        def register_click(e):
            if self.state.register(username.value, password.value, full_name.value, email.value, phone.value):
                self.page.go("/dashboard")
            else:
                error_text.value = "Username already exists"
                self.page.update()
        
        return ft.View(
            "/register",
            [
                ft.AppBar(title=ft.Text("StayEase - Register"), bgcolor=ft.Colors.BLUE),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text("Create an Account", size=24, weight=ft.FontWeight.BOLD),
                            ft.Container(height=20),
                            username,
                            password,
                            full_name,
                            email,
                            phone,
                            error_text,
                            ft.ElevatedButton("Register", on_click=register_click, width=300),
                            ft.TextButton("Already have an account? Login here", on_click=lambda e: self.page.go("/"))
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    alignment=ft.alignment.center,
                    expand=True
                )
            ]
        )
    
    def dashboard_view(self):
        # Search and filter controls
        search_field = ft.TextField(
            label="Search by location",
            width=300,
        )
        
        price_min = ft.Slider(
            min=0, 
            max=1000, 
            divisions=10, 
            label="Min Price: ${value}",
            value=0,
        )
        
        price_max = ft.Slider(
            min=0, 
            max=1000, 
            divisions=10, 
            label="Max Price: ${value}",
            value=1000,
        )
        
        property_type = ft.Dropdown(
            label="Property Type",
            options=[
                ft.dropdown.Option("Any"),
                ft.dropdown.Option("Apartment"),
                ft.dropdown.Option("Villa"),
                ft.dropdown.Option("Cabin"),
                ft.dropdown.Option("House"),
                ft.dropdown.Option("Condominium")
            ],
            value="Any",
        )
        
        bedrooms = ft.Dropdown(
            label="Bedrooms",
            options=[ft.dropdown.Option(str(i)) for i in range(1, 6)],
            value="1",
        )
        
        # Property grid
        properties_grid = ft.GridView(
            expand=1,
            runs_count=2,
            max_extent=300,
            child_aspect_ratio=0.8,
            spacing=5,
            run_spacing=5,
        )
        
        def update_properties_grid():
            properties_grid.controls.clear()
            for property in self.state.get_filtered_properties():
                properties_grid.controls.append(self.create_property_card(property))
            self.page.update()
        
        self.update_properties_grid = update_properties_grid
        
        def update_search(e):
            # Update filters based on UI controls
            
            self.state.search_filters = {
                "location": search_field.value,
                "price_min": int(price_min.value),
                "price_max": int(price_max.value),
                "type": property_type.value,
                "bedrooms": int(bedrooms.value)
            }
            
            self.update_properties_grid()
        
        # Initial load
        update_properties_grid()
        
        return ft.View(
            "/dashboard",
            [
                ft.AppBar(
                    title=ft.Text("StayEase"),
                    bgcolor=ft.Colors.BLUE,
                    actions=[
                        
                        ft.IconButton(ft.Icons.PERSON, on_click=lambda e: self.page.go("/profile")),
                        ft.IconButton(ft.Icons.LOGOUT, on_click=self.logout)
                    ]
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            # Search and filters (initially collapsed)
                            ft.Row(
                                [
                                    ft.Text("Search & Filters", size=16, weight=ft.FontWeight.BOLD),
                                ],
                                alignment=ft.MainAxisAlignment.START
                            ),
                            ft.Column(
                                [
                                    search_field,
                                    ft.Row([ft.Text("Price Range:"), price_min, price_max], wrap=True),
                                    ft.Row([property_type, bedrooms], wrap=True),
                                    ft.ElevatedButton("Apply Filters", on_click=update_search)
                                ],
                            ),
                            
                            # Properties grid
                            ft.Text("Available Properties", size=20, weight=ft.FontWeight.BOLD),
                            properties_grid
                        ],
                        scroll=ft.ScrollMode.AUTO
                    ),
                    padding=10,
                    expand=True
                )
            ],
        )
    
    
    
    def create_property_card(self, property):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Image(
                        src=property["images"][0],
                        width=300,
                        height=200,
                        fit=ft.ImageFit.COVER,
                        border_radius=ft.border_radius.all(10)
                    ),
                    ft.Text(property["title"], weight=ft.FontWeight.BOLD),
                    ft.Text(property["location"]),
                    ft.Row(
                        [
                            ft.Text(f"${property['price']}/night", weight=ft.FontWeight.BOLD),
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.STAR, size=14, color=ft.Colors.AMBER),
                                    ft.Text(f"{property['rating']} ({property['reviews']})")
                                ]
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                ]
            ),
            on_click=lambda e: self.page.go(f"/property/{property['id']}"),
            data=property["id"]
        )
    
    def property_detail_view(self, property_id):
        # Find the property
        property = None
        for p in self.state.properties:
            if p["id"] == property_id:
                property = p
                break
        
        if not property:
            return self.dashboard_view()
        
        # Create image carousel
        images = [ft.Image(src=img, width=400, height=300, fit=ft.ImageFit.COVER) for img in property["images"]]
        image_carousel = ft.Row(images, scroll=ft.ScrollMode.HIDDEN)
        
        # Amenities chips
        amenities = ft.Row(
            [ft.Chip(label=ft.Text(amenity)) for amenity in property["amenities"]],
            spacing=10,
            run_spacing=10,
            wrap=True
        )
        
        # Favorite button
        is_favorite = self.state.is_favorite(property_id)
        favorite_icon = ft.Icons.FAVORITE if is_favorite else ft.Icons.FAVORITE_BORDER
        favorite_button = ft.IconButton(
            icon=favorite_icon,
            icon_color=ft.Colors.RED if is_favorite else ft.Colors.GREY,
            on_click=lambda e: self.toggle_favorite(property_id)
        )
        
        return ft.View(
            f"/property/{property_id}",
            [
                ft.AppBar(
                    title=ft.Text(property["title"]),
                    bgcolor=ft.Colors.BLUE,
                    actions=[
                        favorite_button,
                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self.page.go("/dashboard"))
                    ]
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            image_carousel,
                            ft.Row(
                                [
                                    ft.Text(f"${property['price']}/night", size=24, weight=ft.FontWeight.BOLD),
                                    ft.Row(
                                        [
                                            ft.Icon(ft.Icons.STAR, size=18, color=ft.Colors.AMBER),
                                            ft.Text(f"{property['rating']} ({property['reviews']} reviews)")
                                        ]
                                    )
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                            ),
                            ft.Text(property["location"], size=16, color=ft.Colors.BLUE),
                            ft.Text(property["description"]),
                            ft.Divider(),
                            ft.Text("Amenities", size=18, weight=ft.FontWeight.BOLD),
                            amenities,
                            ft.Divider(),
                            ft.Text("Host Information", size=18, weight=ft.FontWeight.BOLD),
                            ft.Text(f"Hosted by {self.get_host_name(property['host_id'])}"),
                            ft.ElevatedButton("Contact Host", on_click=lambda e: self.contact_host(property))
                        ],
                        scroll=ft.ScrollMode.AUTO
                    ),
                    padding=10,
                    expand=True
                )
            ]
        )
    
    def get_host_name(self, host_id):
        for user in self.state.users:
            if user["id"] == host_id:
                return user["full_name"]
        return "Unknown Host"
    
    def toggle_favorite(self, property_id):
        self.state.toggle_favorite(property_id)
        self.page.go(self.page.route)  # Refresh the current view
    
    def contact_host(self, property):
        host = self.get_host_name(property["host_id"])
        self.page.dialog = ft.AlertDialog(
            title=ft.Text(f"Contact {host}"),
            content=ft.Text(f"Would you like to contact the host of '{property['title']}'?"),
            actions=[
                ft.TextButton("Send Message", on_click=lambda e: self.close_dialog(f"Message sent to {host}")),
                ft.TextButton("Cancel", on_click=lambda e: self.close_dialog())
            ]
        )
        self.page.dialog.open = True
        self.page.update()
    
    def close_dialog(self, message=None):
        self.page.dialog.open = False
        if message:
            self.page.snack_bar = ft.SnackBar(ft.Text(message))
            self.page.snack_bar.open = True
        self.page.update()
    
    def profile_view(self):
        if not self.state.current_user:
            self.page.go("/")
            return
        
        full_name = ft.TextField(label="Full Name", value=self.state.current_user["full_name"])
        email = ft.TextField(label="Email", value=self.state.current_user["email"])
        phone = ft.TextField(label="Phone", value=self.state.current_user["phone"])
        
        def save_profile(e):
            self.state.update_profile(full_name.value, email.value, phone.value)
            self.page.snack_bar = ft.SnackBar(ft.Text("Profile updated successfully"))
            self.page.snack_bar.open = True
            self.page.update()
        
        return ft.View(
            "/profile",
            [
                ft.AppBar(
                    title=ft.Text("Your Profile"),
                    bgcolor=ft.Colors.BLUE,
                    actions=[ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self.page.go("/dashboard"))]
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text("Personal Information", size=20, weight=ft.FontWeight.BOLD),
                            full_name,
                            email,
                            phone,
                            ft.ElevatedButton("Save Changes", on_click=save_profile),
                            ft.Divider(),
                            ft.Text("Account Actions", size=20, weight=ft.FontWeight.BOLD),
                            ft.ElevatedButton("View Favorites", on_click=lambda e: self.view_favorites()),
                            ft.ElevatedButton("Logout", on_click=self.logout, color=ft.Colors.RED)
                        ]
                    ),
                    padding=20,
                    expand=True
                )
            ]
        )
    
    def view_favorites(self):
        favorite_properties = [p for p in self.state.properties if p["id"] in self.state.favorites]
        
        if not favorite_properties:
            self.page.dialog = ft.AlertDialog(
                title=ft.Text("Favorites"),
                content=ft.Text("You haven't added any properties to your favorites yet."),
                actions=[ft.TextButton("OK", on_click=lambda e: self.close_dialog())]
            )
            self.page.dialog.open = True
            self.page.update()
            return
        
        # Create a simple list of favorites
        favorites_list = ft.Column()
        for prop in favorite_properties:
            favorites_list.controls.append(
                ft.ListTile(
                    title=ft.Text(prop["title"]),
                    subtitle=ft.Text(prop["location"]),
                    on_click=lambda e, p=prop: self.page.go(f"/property/{p['id']}")
                )
            )
        
        self.page.dialog = ft.AlertDialog(
            title=ft.Text("Your Favorites"),
            content=ft.Container(content=favorites_list, width=400, height=300),
            actions=[ft.TextButton("Close", on_click=lambda e: self.close_dialog())]
        )
        self.page.dialog.open = True
        self.page.update()
    
    def logout(self, e=None):
        self.state.current_user = None
        self.page.go("/")

def main(page: ft.Page):
    app = PropertyApp(page)
    

if __name__ == "__main__":
    ft.app(target=main)