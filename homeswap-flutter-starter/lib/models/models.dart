class Property {
  final String id;
  final String title;
  final String? description;
  final String? city;
  final String? country;
  final double? latitude;
  final double? longitude;
  final int? capacity;
  final String? rules;
  final List<String>? amenities;

  Property({
    required this.id,
    required this.title,
    this.description,
    this.city,
    this.country,
    this.latitude,
    this.longitude,
    this.capacity,
    this.rules,
    this.amenities,
  });

  factory Property.fromJson(Map<String, dynamic> j) {
    return Property(
      id: j['id'],
      title: j['title'] ?? '',
      description: j['description'],
      city: j['city'],
      country: j['country'],
      latitude: (j['latitude'] as num?)?.toDouble(),
      longitude: (j['longitude'] as num?)?.toDouble(),
      capacity: (j['capacity'] as num?)?.toInt(),
      rules: j['rules'],
      amenities: (j['amenities'] as List?)?.map((e) => e.toString()).toList(),
    );
  }

  Map<String, dynamic> toCreateJson() => {
    'title': title,
    'description': description,
    'city': city,
    'country': country,
    'latitude': latitude,
    'longitude': longitude,
    'capacity': capacity,
    'rules': rules,
    'amenities': amenities,
  };
}

class Availability {
  final String id;
  final String propertyId;
  final DateTime startDate;
  final DateTime endDate;
  final int minNights;
  final int maxNights;

  Availability({
    required this.id,
    required this.propertyId,
    required this.startDate,
    required this.endDate,
    required this.minNights,
    required this.maxNights,
  });

  factory Availability.fromJson(Map<String, dynamic> j) {
    return Availability(
      id: j['id'],
      propertyId: j['property_id'],
      startDate: DateTime.parse(j['start_date']),
      endDate: DateTime.parse(j['end_date']),
      minNights: j['min_nights'],
      maxNights: j['max_nights'],
    );
  }
}
