import 'package:flutter/material.dart';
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
