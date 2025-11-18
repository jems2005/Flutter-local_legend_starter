import 'package:flutter/material.dart';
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
