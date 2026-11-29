# Lab 2: Pharmaceutical Distribution Company

Large-scale OOP model for a Pharmaceutical Distribution Company demonstrating encapsulation, associations, custom exceptions, and domain logic across 51 classes.

## Architecture Overview
- **Core:** `Manufacturer`, `Medicine`, `Batch`, `Warehouse`, `ColdStorageZone`
- **Logistics:** `Order`, `OrderLine`, `Shipment`, `Vehicle`, `Route`, `Driver`
- **Personnel:** `Client`, `Pharmacy`, `Hospital`, `Doctor`, `Pharmacist`, `Employee`, `SalesManager`, `LogisticsManager`
- **Finance:** `Invoice`, `Payment`, `Discount`, `PriceList`, `ReturnRequest`, `RefundService`
- **Utilities:** `Supplier`, `Contract`, `Recall`, `QualityControl`, `TemperatureLog`, `InventoryAnalyzer`
- **Exceptions:** 13 custom exceptions.

## Class Blueprint

### 1. Main System
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Manufacturer | 4 | 1 | Medicine |
| Medicine | 5 | 3 | Manufacturer, Batch |
| Batch | 5 | 2 | Medicine |
| Warehouse | 3 | 2 | - |
| ColdStorageZone | 4 | 1 | - |

### 2. Vehicles & Transport
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Vehicle | 3 | 1 | - |
| Route | 3 | 0 | - |
| Shipment | 5 | 2 | Order, Vehicle, Driver, Route |
| Driver | 3 | 1 | Shipment |
| LogisticsManager | 2 | 1 | Shipment |

### 3. Clients & Prescriptions
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Client | 3 | 1 | Order |
| Pharmacy | 3 | 1 | Client |
| Hospital | 3 | 1 | Client |
| Doctor | 2 | 1 | Prescription |
| Pharmacist | 2 | 1 | Prescription |
| Prescription | 5 | 1 | Doctor, Medicine |

### 4. Personnel
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Employee | 3 | 1 | - |
| SalesManager | 4 | 2 | - |

### 5. Finance & Analytics
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Order | 4 | 3 | Client, OrderLine |
| OrderLine | 2 | 1 | Medicine, Order |
| Invoice | 4 | 1 | Order |
| Payment | 3 | 1 | Invoice |
| Discount | 2 | 1 | - |
| PriceList | 2 | 1 | Medicine |
| ReturnRequest | 3 | 1 | Order |
| RefundService | 1 | 1 | Payment |

### 6. Utilities & Support
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Supplier | 4 | 2 | Batch |
| Contract | 4 | 1 | Supplier |
| Recall | 3 | 1 | Batch |
| QualityControl | 2 | 1 | - |
| AuditRecord | 3 | 1 | - |
| TemperatureLog | 2 | 1 | ColdStorageZone |
| Barcode | 1 | 1 | - |
| SerialNumber | 2 | 1 | - |
| BatchTracker | 2 | 1 | Batch |

### 7. Metrics & Customer Service
| Class | Fields | Methods | Associations |
|---|---|---|---|
| InventoryAnalyzer | 1 | 1 | Warehouse |
| DemandForecaster | 1 | 1 | Medicine |
| ReorderPlanner | 2 | 1 | InventoryAnalyzer |
| Report | 2 | 1 | - |
| ReportGenerator | 1 | 1 | SalesManager |
| NotificationService | 1 | 1 | - |
| PaymentGateway | 1 | 1 | - |
| LoyaltyProgram | 2 | 1 | Client |
| Complaint | 3 | 1 | Client |
| Insurance | 2 | 1 | - |
| License | 2 | 1 | - |
| Regulation | 2 | 1 | - |
| ContactInfo | 2 | 1 | - |
| Address | 3 | 1 | - |
| Company | 3 | 1 | Department |
| Department | 2 | 1 | Employee |
| User | 2 | 1 | - |

## Custom Exceptions (13)
1. `PharmaException`
2. `InsufficientStockException`
3. `InvalidMedicineDataException`
4. `ExpiredBatchException`
5. `PrescriptionRequiredException`
6. `OrderNotFoundException`
7. `InvalidOrderStateException`
8. `SupplierNotApprovedException`
9. `ColdChainViolationException`
10. `InvalidClientDataException`
11. `DuplicateMedicineException`
12. `PaymentFailedException`
13. `WarehouseCapacityException`

## Domain Logic
When an `Order` is submitted, the system verifies the `Medicine` stock. If available, the `Client` is assigned and stock is deducted. If stock is insufficient, an `InsufficientStockException` is raised. If the medicine requires a prescription, the `Pharmacist` must validate it before dispensing.