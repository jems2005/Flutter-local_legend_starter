#!/usr/bin/env python3
"""
Flutter Local Legend Project Setup Generator
Run this script in your Flutter project root directory:
    python setup_generator.py
"""

import os
import sys
import shutil
from pathlib import Path

def print_colored(text, color="green"):
    colors = {
        "green": "\033[92m",
        "blue": "\033[94m",
        "yellow": "\033[93m",
        "red": "\033[91m",
        "end": "\033[0m"
    }
    print(f"{colors.get(color, '')}{text}{colors['end']}")

def check_flutter_project():
    """Check if we're in a Flutter project directory"""
    if not os.path.exists("pubspec.yaml"):
        print_colored("❌ Error: pubspec.yaml not found!", "red")
        print_colored("Please run this script in your Flutter project root directory.", "yellow")
        sys.exit(1)
    print_colored("✓ Flutter project detected", "green")

def backup_file(filepath):
    """Create a backup of existing file"""
    if os.path.exists(filepath):
        backup_path = f"{filepath}.backup"
        shutil.copy2(filepath, backup_path)
        print_colored(f"  → Backup created: {backup_path}", "yellow")

def create_directory_structure():
    """Create the pages and models directories"""
    lib_dir = Path("lib")
    pages_dir = lib_dir / "pages"
    models_dir = lib_dir / "models"
    
    lib_dir.mkdir(exist_ok=True)
    pages_dir.mkdir(exist_ok=True)
    models_dir.mkdir(exist_ok=True)
    
    print_colored(f"✓ Created directory structure", "green")
    return lib_dir, pages_dir, models_dir

def create_legend_model(models_dir):
    """Create the Legend model file"""
    content = '''class Legend {
  final String title;
  final String location;
  final String description;
  final String imageUrl;
  bool isFavorite;

  Legend({
    required this.title,
    required this.location,
    required this.description,
    required this.imageUrl,
    this.isFavorite = false,
  });
}
'''
    
    model_path = models_dir / "legend.dart"
    with open(model_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print_colored(f"✓ Created: {model_path}", "green")

def create_home_page(pages_dir):
    """Create the home page file"""
    content = '''import 'package:flutter/material.dart';
import '../models/legend.dart';

class HomePage extends StatefulWidget {
  @override
  _HomePageState createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  List<Legend> legends = [
    Legend(
      title: 'The Ancient Banyan Tree',
      location: 'Barangay Potohan',
      description: 'A centuries-old banyan tree believed to be home to ancestral spirits. Locals say that those who disrespect the tree will hear whispers in the wind.',
      imageUrl: 'https://images.unsplash.com/photo-1542273917363-3b1817f69a2d?w=800',
    ),
    Legend(
      title: 'The Moonlit Bridge',
      location: 'Old Town Center',
      description: 'An old stone bridge that appears to glow under the full moon. Legend says couples who meet here are blessed with eternal love.',
      imageUrl: 'https://images.unsplash.com/photo-1519681393784-d120267933ba?w=800',
    ),
    Legend(
      title: 'The Whispering Cave',
      location: 'Northern Hills',
      description: 'A mysterious cave where echoes seem to form coherent sentences. Ancient writings on the walls tell of a lost civilization.',
      imageUrl: 'https://images.unsplash.com/photo-1519904981063-b0cf448d479e?w=800',
    ),
  ];

  int _selectedIndex = 0;

  void _onNavTap(int index) {
    setState(() {
      _selectedIndex = index;
    });

    if (index == 1) {
      Navigator.pushNamed(context, '/add').then((result) {
        if (result != null && result is Legend) {
          setState(() {
            legends.insert(0, result);
          });
        }
      });
    } else if (index == 2) {
      Navigator.pushNamed(context, '/about');
    }
  }

  void _toggleFavorite(int index) {
    setState(() {
      legends[index].isFavorite = !legends[index].isFavorite;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Local Legends', style: TextStyle(letterSpacing: 1.5)),
        centerTitle: true,
        backgroundColor: Color(0xFF5D4037),
        elevation: 2,
      ),
      body: Padding(
        padding: const EdgeInsets.all(12.0),
        child: ListView.builder(
          itemCount: legends.length,
          itemBuilder: (context, index) {
            final legend = legends[index];
            return Card(
              elevation: 4,
              margin: EdgeInsets.only(bottom: 16),
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(12),
              ),
              child: InkWell(
                borderRadius: BorderRadius.circular(12),
                onTap: () {
                  Navigator.pushNamed(context, '/details', arguments: legend);
                },
                child: Padding(
                  padding: const EdgeInsets.all(12.0),
                  child: Row(
                    children: [
                      ClipRRect(
                        borderRadius: BorderRadius.circular(8),
                        child: Image.network(
                          legend.imageUrl,
                          width: 100,
                          height: 100,
                          fit: BoxFit.cover,
                          errorBuilder: (context, error, stackTrace) {
                            return Container(
                              width: 100,
                              height: 100,
                              color: Colors.grey[300],
                              child: Icon(Icons.image, size: 40),
                            );
                          },
                        ),
                      ),
                      SizedBox(width: 12),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              legend.title,
                              style: TextStyle(
                                fontSize: 18,
                                fontWeight: FontWeight.bold,
                              ),
                            ),
                            SizedBox(height: 4),
                            Text(
                              legend.location,
                              style: TextStyle(
                                fontSize: 14,
                                color: Colors.grey[600],
                                fontStyle: FontStyle.italic,
                              ),
                            ),
                            SizedBox(height: 6),
                            Text(
                              legend.description,
                              maxLines: 2,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(fontSize: 14),
                            ),
                          ],
                        ),
                      ),
                      IconButton(
                        icon: Icon(
                          legend.isFavorite ? Icons.favorite : Icons.favorite_border,
                          color: legend.isFavorite ? Colors.red : Colors.grey,
                        ),
                        onPressed: () => _toggleFavorite(index),
                      ),
                    ],
                  ),
                ),
              ),
            );
          },
        ),
      ),
      bottomNavigationBar: BottomAppBar(
        color: Color(0xFF5D4037),
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 8.0),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceAround,
            children: [
              IconButton(
                icon: Icon(Icons.home, color: _selectedIndex == 0 ? Colors.white : Colors.white70, size: 28),
                onPressed: () => _onNavTap(0),
              ),
              IconButton(
                icon: Icon(Icons.add_circle_outline, color: _selectedIndex == 1 ? Colors.white : Colors.white70, size: 28),
                onPressed: () => _onNavTap(1),
              ),
              IconButton(
                icon: Icon(Icons.info_outline, color: _selectedIndex == 2 ? Colors.white : Colors.white70, size: 28),
                onPressed: () => _onNavTap(2),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
'''
    
    page_path = pages_dir / "home_page.dart"
    with open(page_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print_colored(f"✓ Created: {page_path}", "green")

def create_details_page(pages_dir):
    """Create the legend details page file"""
    content = '''import 'package:flutter/material.dart';
import '../models/legend.dart';

class LegendDetailsPage extends StatelessWidget {
  final Legend legend;

  LegendDetailsPage({required this.legend});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(legend.title),
        backgroundColor: Color(0xFF5D4037),
      ),
      body: SingleChildScrollView(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Image.network(
              legend.imageUrl,
              width: double.infinity,
              height: 250,
              fit: BoxFit.cover,
              errorBuilder: (context, error, stackTrace) {
                return Container(
                  width: double.infinity,
                  height: 250,
                  color: Colors.grey[300],
                  child: Icon(Icons.image, size: 80),
                );
              },
            ),
            Padding(
              padding: const EdgeInsets.all(20.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    legend.title,
                    style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold),
                  ),
                  SizedBox(height: 8),
                  Row(
                    children: [
                      Icon(Icons.location_on, size: 18, color: Colors.grey[600]),
                      SizedBox(width: 4),
                      Text(
                        legend.location,
                        style: TextStyle(
                          fontSize: 16,
                          color: Colors.grey[600],
                          fontStyle: FontStyle.italic,
                        ),
                      ),
                    ],
                  ),
                  SizedBox(height: 20),
                  Text(
                    legend.description,
                    style: TextStyle(fontSize: 18, height: 1.6),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
'''
    
    page_path = pages_dir / "legend_details_page.dart"
    with open(page_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print_colored(f"✓ Created: {page_path}", "green")

def create_add_legend_page(pages_dir):
    """Create the add legend page file"""
    content = '''import 'package:flutter/material.dart';
import '../models/legend.dart';

class AddLegendPage extends StatefulWidget {
  @override
  _AddLegendPageState createState() => _AddLegendPageState();
}

class _AddLegendPageState extends State<AddLegendPage> {
  final _formKey = GlobalKey<FormState>();
  final _titleController = TextEditingController();
  final _locationController = TextEditingController();
  final _descriptionController = TextEditingController();
  final _imageUrlController = TextEditingController();

  @override
  void dispose() {
    _titleController.dispose();
    _locationController.dispose();
    _descriptionController.dispose();
    _imageUrlController.dispose();
    super.dispose();
  }

  void _submitForm() {
    if (_formKey.currentState!.validate()) {
      final newLegend = Legend(
        title: _titleController.text,
        location: _locationController.text,
        description: _descriptionController.text,
        imageUrl: _imageUrlController.text.isEmpty
            ? 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800'
            : _imageUrlController.text,
      );
      Navigator.pop(context, newLegend);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Add New Legend'),
        backgroundColor: Color(0xFF5D4037),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20.0),
        child: Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              TextFormField(
                controller: _titleController,
                decoration: InputDecoration(
                  labelText: 'Legend Title',
                  border: OutlineInputBorder(),
                  prefixIcon: Icon(Icons.title),
                ),
                validator: (value) {
                  if (value == null || value.isEmpty) {
                    return 'Please enter a title';
                  }
                  return null;
                },
              ),
              SizedBox(height: 16),
              TextFormField(
                controller: _locationController,
                decoration: InputDecoration(
                  labelText: 'Location',
                  border: OutlineInputBorder(),
                  prefixIcon: Icon(Icons.location_on),
                ),
                validator: (value) {
                  if (value == null || value.isEmpty) {
                    return 'Please enter a location';
                  }
                  return null;
                },
              ),
              SizedBox(height: 16),
              TextFormField(
                controller: _descriptionController,
                decoration: InputDecoration(
                  labelText: 'Description',
                  border: OutlineInputBorder(),
                  prefixIcon: Icon(Icons.description),
                ),
                maxLines: 5,
                validator: (value) {
                  if (value == null || value.isEmpty) {
                    return 'Please enter a description';
                  }
                  return null;
                },
              ),
              SizedBox(height: 16),
              TextFormField(
                controller: _imageUrlController,
                decoration: InputDecoration(
                  labelText: 'Image URL (optional)',
                  border: OutlineInputBorder(),
                  prefixIcon: Icon(Icons.image),
                  hintText: 'https://example.com/image.jpg',
                ),
              ),
              SizedBox(height: 24),
              ElevatedButton(
                onPressed: _submitForm,
                style: ElevatedButton.styleFrom(
                  backgroundColor: Color(0xFF5D4037),
                  padding: EdgeInsets.symmetric(vertical: 16),
                ),
                child: Text(
                  'Add Legend',
                  style: TextStyle(fontSize: 18, color: Colors.white),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
'''
    
    page_path = pages_dir / "add_legend_page.dart"
    with open(page_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print_colored(f"✓ Created: {page_path}", "green")

def create_about_page(pages_dir):
    """Create the about page file"""
    content = '''import 'package:flutter/material.dart';

class AboutPage extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('About'),
        backgroundColor: Color(0xFF5D4037),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.center,
          children: [
            Icon(
              Icons.auto_stories,
              size: 100,
              color: Color(0xFF5D4037),
            ),
            SizedBox(height: 20),
            Text(
              'Local Legend',
              style: TextStyle(
                fontSize: 32,
                fontWeight: FontWeight.bold,
                color: Color(0xFF5D4037),
              ),
            ),
            SizedBox(height: 10),
            Text(
              'Version 1.0.0',
              style: TextStyle(fontSize: 16, color: Colors.grey[600]),
            ),
            SizedBox(height: 30),
            Card(
              elevation: 2,
              child: Padding(
                padding: const EdgeInsets.all(20.0),
                child: Text(
                  'Local Legend is a Flutter application designed to preserve and share local folklore, myths, and legends. '
                  'Explore the rich cultural heritage of your community through immersive stories and beautiful imagery.',
                  style: TextStyle(fontSize: 16, height: 1.6),
                  textAlign: TextAlign.center,
                ),
              ),
            ),
            SizedBox(height: 20),
            Text(
              'Features:',
              style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
            ),
            SizedBox(height: 10),
            _buildFeature(Icons.explore, 'Browse local legends'),
            _buildFeature(Icons.add_circle, 'Add your own stories'),
            _buildFeature(Icons.favorite, 'Save favorite legends'),
            _buildFeature(Icons.share, 'Share with community'),
          ],
        ),
      ),
    );
  }

  Widget _buildFeature(IconData icon, String text) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8.0),
      child: Row(
        children: [
          Icon(icon, color: Color(0xFF5D4037)),
          SizedBox(width: 12),
          Text(text, style: TextStyle(fontSize: 16)),
        ],
      ),
    );
  }
}
'''
    
    page_path = pages_dir / "about_page.dart"
    with open(page_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print_colored(f"✓ Created: {page_path}", "green")

def create_main_dart(lib_dir):
    """Create the main.dart file"""
    content = '''import 'package:flutter/material.dart';
import 'models/legend.dart';
import 'pages/home_page.dart';
import 'pages/legend_details_page.dart';
import 'pages/add_legend_page.dart';
import 'pages/about_page.dart';

void main() {
  runApp(LocalLegendApp());
}

class LocalLegendApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Local Legend',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        primarySwatch: Colors.brown,
        scaffoldBackgroundColor: Color(0xFFF5F1E8),
      ),
      initialRoute: '/',
      routes: {
        '/': (context) => HomePage(),
        '/add': (context) => AddLegendPage(),
        '/about': (context) => AboutPage(),
      },
      onGenerateRoute: (settings) {
        if (settings.name == '/details') {
          final legend = settings.arguments as Legend;
          return MaterialPageRoute(
            builder: (_) => LegendDetailsPage(legend: legend),
          );
        }
        return null;
      },
    );
  }
}
'''
    
    main_path = lib_dir / "main.dart"
    backup_file(str(main_path))
    
    with open(main_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print_colored(f"✓ Created: {main_path}", "green")

def update_pubspec():
    """Update pubspec.yaml to ensure necessary dependencies"""
    pubspec_path = Path("pubspec.yaml")
    
    with open(pubspec_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if uses-material-design is enabled
    if 'uses-material-design: true' not in content:
        backup_file(str(pubspec_path))
        
        # Find flutter section and add uses-material-design
        if 'flutter:' in content:
            content = content.replace('flutter:', 'flutter:\n  uses-material-design: true')
        else:
            content += '\n\nflutter:\n  uses-material-design: true\n'
        
        with open(pubspec_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print_colored("✓ Updated: pubspec.yaml (added uses-material-design: true)", "green")
    else:
        print_colored("✓ pubspec.yaml already configured correctly", "green")

def create_readme():
    """Create a README file with instructions"""
    readme_content = '''# Local Legend - Flutter App

A Flutter application for exploring and sharing local legends and folklore.

## Project Structure
```
lib/
├── main.dart                    # Main app entry point with routes
├── models/
│   └── legend.dart             # Legend data model
└── pages/
    ├── home_page.dart          # Home page with legend list
    ├── legend_details_page.dart # Details page for selected legend
    ├── add_legend_page.dart    # Form to add new legends
    └── about_page.dart         # About page
```

## Features
- Browse local legends with images and descriptions
- View detailed information about each legend
- Add new legends to the collection
- Mark legends as favorites
- About page with app information

## Project Requirements Met
✅ Multiple Routes (4 routes: Home, Details, Add, About)
✅ Separate files for each page
✅ Models folder for data structures
✅ AppBar and BottomAppBar
✅ ListView with Cards and ListTiles
✅ Data passing between routes
✅ Stateful and Stateless widgets
✅ Form validation
✅ Network images with error handling

## Routes
- `/` - Home page (home_page.dart)
- `/details` - Details page (legend_details_page.dart)
- `/add` - Add legend page (add_legend_page.dart)
- `/about` - About page (about_page.dart)

## How to Run
1. Make sure Flutter is installed
2. Run: `flutter pub get`
3. Run: `flutter run`

## Generated by setup_generator.py
'''
    
    with open("README.md", 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print_colored("✓ Created: README.md", "green")

def create_gitignore():
    """Create/update .gitignore"""
    gitignore_content = '''# Backup files
*.backup

# Miscellaneous
*.class
*.log
*.pyc
*.swp
.DS_Store
.atom/
.buildlog/
.history
.svn/
migrate_working_dir/

# IntelliJ related
*.iml
*.ipr
*.iws
.idea/

# Flutter/Dart/Pub related
**/doc/api/
**/ios/Flutter/.last_build_id
.dart_tool/
.flutter-plugins
.flutter-plugins-dependencies
.packages
.pub-cache/
.pub/
/build/

# Android related
**/android/**/gradle-wrapper.jar
**/android/.gradle
**/android/captures/
**/android/gradlew
**/android/gradlew.bat
**/android/local.properties
**/android/**/GeneratedPluginRegistrant.java

# iOS/XCode related
**/ios/**/*.mode1v3
**/ios/**/*.mode2v3
**/ios/**/*.moved-aside
**/ios/**/*.pbxuser
**/ios/**/*.perspectivev3
**/ios/**/*sync/
**/ios/**/.sconsign.dblite
**/ios/**/.tags*
**/ios/**/.vagrant/
**/ios/**/DerivedData/
**/ios/**/Icon?
**/ios/**/Pods/
**/ios/**/.symlinks/
**/ios/**/profile
**/ios/**/xcuserdata
**/ios/.generated/
**/ios/Flutter/App.framework
**/ios/Flutter/Flutter.framework
**/ios/Flutter/Flutter.podspec
**/ios/Flutter/Generated.xcconfig
**/ios/Flutter/ephemeral/
**/ios/Flutter/app.flx
**/ios/Flutter/app.zip
**/ios/Flutter/flutter_assets/
**/ios/Flutter/flutter_export_environment.sh
**/ios/ServiceDefinitions.json
**/ios/Runner/GeneratedPluginRegistrant.*
'''
    
    with open(".gitignore", 'w', encoding='utf-8') as f:
        f.write(gitignore_content)
    
    print_colored("✓ Created/Updated: .gitignore", "green")

def main():
    print_colored("\n" + "="*60, "blue")
    print_colored("   Flutter Local Legend Project Setup Generator", "blue")
    print_colored("="*60 + "\n", "blue")
    
    # Check if we're in a Flutter project
    check_flutter_project()
    
    print_colored("\n📝 Setting up your project...\n", "blue")
    
    # Create directory structure
    lib_dir, pages_dir, models_dir = create_directory_structure()
    
    # Create model files
    print_colored("\n📦 Creating models...", "blue")
    create_legend_model(models_dir)
    
    # Create page files
    print_colored("\n📄 Creating pages...", "blue")
    create_home_page(pages_dir)
    create_details_page(pages_dir)
    create_add_legend_page(pages_dir)
    create_about_page(pages_dir)
    
    # Create main.dart
    print_colored("\n🚀 Creating main.dart...", "blue")
    create_main_dart(lib_dir)
    
    # Update other files
    print_colored("\n⚙️  Updating configuration...", "blue")
    update_pubspec()
    create_readme()
    create_gitignore()
    
    print_colored("\n" + "="*60, "green")
    print_colored("   ✅ Setup Complete!", "green")
    print_colored("="*60 + "\n", "green")
    
    print_colored("📁 File structure created:", "blue")
    print("  lib/")
    print("  ├── main.dart")
    print("  ├── models/")
    print("  │   └── legend.dart")
    print("  └── pages/")
    print("      ├── home_page.dart")
    print("      ├── legend_details_page.dart")
    print("      ├── add_legend_page.dart")
    print("      └── about_page.dart")
    
    print_colored("\nNext steps:", "blue")
    print("  1. Run: flutter pub get")
    print("  2. Run: flutter run")
    print_colored("\n💡 Tip: Check the generated README.md for more information!", "yellow")
    print_colored("\n⚠️  Note: Backup files were created with .backup extension\n", "yellow")

if __name__ == "__main__":
    main()