import 'package:flutter/material.dart';
import 'screens/property_list_screen.dart';

void main() {
  runApp(const HomeSwapApp());
}

class HomeSwapApp extends StatelessWidget {
  const HomeSwapApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'HomeSwap',
      theme: ThemeData(useMaterial3: true),
      home: const PropertyListScreen(),
    );
  }
}
