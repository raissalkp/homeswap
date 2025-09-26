import 'package:flutter/material.dart';
import '../api/api_client.dart';
import '../models/models.dart';
import 'property_form_screen.dart';
import 'availability_screen.dart';

class PropertyListScreen extends StatefulWidget {
  const PropertyListScreen({super.key});

  @override
  State<PropertyListScreen> createState() => _PropertyListScreenState();
}

class _PropertyListScreenState extends State<PropertyListScreen> {
  final ApiClient api = ApiClient();
  final TextEditingController jwtCtrl = TextEditingController();
  List<Property> properties = [];
  bool loading = false;
  String? error;

  @override
  void dispose() {
    jwtCtrl.dispose();
    super.dispose();
  }

  Future<void> load() async {
    setState(() { loading = true; error = null; });
    try {
      final res = await api.getJson('/properties?page=1&limit=20');
      final items = (res['items'] as List).map((e) => Property.fromJson(e)).toList();
      setState(() { properties = items; });
    } catch (e) {
      setState(() { error = e.toString(); });
    } finally {
      setState(() { loading = false; });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('HomeSwap — Properties')),
      body: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          children: [
            Row(children: [
              Expanded(
                child: TextField(
                  controller: jwtCtrl,
                  decoration: const InputDecoration(
                    labelText: 'JWT (paste here)',
                    border: OutlineInputBorder(),
                  ),
                ),
              ),
              const SizedBox(width: 8),
              ElevatedButton(
                onPressed: () {
                  api.jwt = jwtCtrl.text.trim();
                  load();
                },
                child: const Text('Load'),
              ),
            ]),
            const SizedBox(height: 12),
            if (loading) const LinearProgressIndicator(),
            if (error != null) Text(error!, style: const TextStyle(color: Colors.red)),
            Expanded(
              child: ListView.builder(
                itemCount: properties.length,
                itemBuilder: (context, i) {
                  final p = properties[i];
                  return Card(
                    child: ListTile(
                      title: Text(p.title),
                      subtitle: Text('${p.city ?? ''}, ${p.country ?? ''} — cap: ${p.capacity ?? 0}'),
                      trailing: IconButton(
                        icon: const Icon(Icons.event_available),
                        onPressed: () {
                          Navigator.push(context, MaterialPageRoute(
                            builder: (_) => AvailabilityScreen(api: api, propertyId: p.id, title: p.title),
                          ));
                        },
                      ),
                    ),
                  );
                },
              ),
            ),
            const SizedBox(height: 12),
            SizedBox(
              width: double.infinity,
              child: ElevatedButton.icon(
                icon: const Icon(Icons.add),
                label: const Text('Create Property'),
                onPressed: () async {
                  final created = await Navigator.push(context, MaterialPageRoute(
                    builder: (_) => PropertyFormScreen(api: api),
                  ));
                  if (created == true) {
                    load();
                  }
                },
              ),
            )
          ],
        ),
      ),
    );
  }
}
