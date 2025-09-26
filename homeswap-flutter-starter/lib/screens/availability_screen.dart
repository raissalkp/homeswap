import 'package:flutter/material.dart';
import '../api/api_client.dart';
import '../models/models.dart';

class AvailabilityScreen extends StatefulWidget {
  final ApiClient api;
  final String propertyId;
  final String title;

  const AvailabilityScreen({super.key, required this.api, required this.propertyId, required this.title});

  @override
  State<AvailabilityScreen> createState() => _AvailabilityScreenState();
}

class _AvailabilityScreenState extends State<AvailabilityScreen> {
  List<Availability> slots = [];
  bool loading = false;
  String? error;

  final start = TextEditingController(text: '2025-07-01');
  final end = TextEditingController(text: '2025-07-15');
  final minN = TextEditingController(text: '3');
  final maxN = TextEditingController(text: '14');

  Future<void> load() async {
    setState(() { loading = true; error = null; });
    try {
      final res = await widget.api.getJson('/properties/${widget.propertyId}/availability');
      final list = (res as List).map((e) => Availability.fromJson(e)).toList();
      setState(() { slots = list; });
    } catch (e) {
      setState(() { error = e.toString(); });
    } finally {
      setState(() { loading = false; });
    }
  }

  Future<void> addSlot() async {
    setState(() { loading = true; error = null; });
    try {
      await widget.api.postJson('/properties/${widget.propertyId}/availability', {
        'start_date': start.text,
        'end_date': end.text,
        'min_nights': int.tryParse(minN.text) ?? 1,
        'max_nights': int.tryParse(maxN.text) ?? 30,
      });
      await load();
    } catch (e) {
      setState(() { error = e.toString(); });
    } finally {
      setState(() { loading = false; });
    }
  }

  @override
  void initState() {
    super.initState();
    load();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Availability — ${widget.title}')),
      body: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          children: [
            if (loading) const LinearProgressIndicator(),
            if (error != null) Text(error!, style: const TextStyle(color: Colors.red)),
            Row(
              children: [
                Expanded(child: TextField(controller: start, decoration: const InputDecoration(labelText: 'Start (YYYY-MM-DD)'))),
                const SizedBox(width: 8),
                Expanded(child: TextField(controller: end, decoration: const InputDecoration(labelText: 'End (YYYY-MM-DD)'))),
              ],
            ),
            Row(
              children: [
                Expanded(child: TextField(controller: minN, decoration: const InputDecoration(labelText: 'Min nights'), keyboardType: TextInputType.number)),
                const SizedBox(width: 8),
                Expanded(child: TextField(controller: maxN, decoration: const InputDecoration(labelText: 'Max nights'), keyboardType: TextInputType.number)),
              ],
            ),
            const SizedBox(height: 8),
            SizedBox(
              width: double.infinity,
              child: ElevatedButton(onPressed: addSlot, child: const Text('Add Availability')),
            ),
            const SizedBox(height: 8),
            Expanded(
              child: ListView.builder(
                itemCount: slots.length,
                itemBuilder: (context, i) {
                  final a = slots[i];
                  return Card(
                    child: ListTile(
                      title: Text('${a.startDate.toIso8601String().split("T").first} → ${a.endDate.toIso8601String().split("T").first}'),
                      subtitle: Text('Min ${a.minNights} / Max ${a.maxNights} nights'),
                    ),
                  );
                },
              ),
            )
          ],
        ),
      ),
    );
  }
}
