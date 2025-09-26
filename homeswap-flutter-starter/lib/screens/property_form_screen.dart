import 'package:flutter/material.dart';
import '../api/api_client.dart';
import '../models/models.dart';

class PropertyFormScreen extends StatefulWidget {
  final ApiClient api;
  const PropertyFormScreen({super.key, required this.api});

  @override
  State<PropertyFormScreen> createState() => _PropertyFormScreenState();
}

class _PropertyFormScreenState extends State<PropertyFormScreen> {
  final _formKey = GlobalKey<FormState>();
  final title = TextEditingController();
  final city = TextEditingController();
  final country = TextEditingController();
  final lat = TextEditingController(text: '38.7223');
  final lng = TextEditingController(text: '-9.1393');
  final capacity = TextEditingController(text: '2');
  final amenities = TextEditingController(text: 'wifi,kitchen');

  bool saving = false;
  String? error;

  @override
  void dispose() {
    title.dispose(); city.dispose(); country.dispose();
    lat.dispose(); lng.dispose(); capacity.dispose(); amenities.dispose();
    super.dispose();
  }

  Future<void> submit() async {
    if (!_formKey.currentState!.validate()) return;
    setState(() { saving = true; error = null; });
    try {
      await widget.api.postJson('/properties', {
        'title': title.text,
        'description': 'Created from Flutter app',
        'city': city.text,
        'country': country.text,
        'latitude': double.tryParse(lat.text) ?? 0,
        'longitude': double.tryParse(lng.text) ?? 0,
        'capacity': int.tryParse(capacity.text) ?? 1,
        'rules': 'No smoking',
        'amenities': amenities.text.split(',').map((e) => e.trim()).where((e) => e.isNotEmpty).toList(),
      });
      if (context.mounted) Navigator.pop(context, true);
    } catch (e) {
      setState(() { error = e.toString(); });
    } finally {
      setState(() { saving = false; });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('New Property')),
      body: Padding(
        padding: const EdgeInsets.all(12),
        child: Form(
          key: _formKey,
          child: ListView(
            children: [
              TextFormField(controller: title, decoration: const InputDecoration(labelText: 'Title'), validator: (v)=> v==null||v.isEmpty? 'Required': null),
              TextFormField(controller: city, decoration: const InputDecoration(labelText: 'City'), validator: (v)=> v==null||v.isEmpty? 'Required': null),
              TextFormField(controller: country, decoration: const InputDecoration(labelText: 'Country'), validator: (v)=> v==null||v.isEmpty? 'Required': null),
              TextFormField(controller: lat, decoration: const InputDecoration(labelText: 'Latitude'), keyboardType: TextInputType.number),
              TextFormField(controller: lng, decoration: const InputDecoration(labelText: 'Longitude'), keyboardType: TextInputType.number),
              TextFormField(controller: capacity, decoration: const InputDecoration(labelText: 'Capacity'), keyboardType: TextInputType.number),
              TextFormField(controller: amenities, decoration: const InputDecoration(labelText: 'Amenities (csv)')),
              const SizedBox(height: 16),
              if (saving) const LinearProgressIndicator(),
              if (error != null) Text(error!, style: const TextStyle(color: Colors.red)),
              const SizedBox(height: 8),
              ElevatedButton(onPressed: submit, child: const Text('Create'))
            ],
          ),
        ),
      ),
    );
  }
}
