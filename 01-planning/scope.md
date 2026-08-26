# Test Scope - E-commerce Checkout Flow

## What is this?
This document defines what is included and excluded from the testing scope.

## In Scope ✅

### Checkout Process
- Add products to cart
- View cart and update quantities
- Apply discount codes
- Enter shipping information
- Select shipping method
- Enter payment information
- Review order before submission
- Complete purchase
- Receive order confirmation

### Payment Methods
- Credit/Debit card (Visa, Mastercard)
- PayPal
- Bank transfer

### Browsers
- Chrome (latest)
- Firefox (latest)

### User Scenarios
- Guest checkout
- Registered user checkout
- Returning customer with saved address

## Out of Scope ❌

### Not Tested
- Mobile app (web only)
- Safari browser
- International payment methods (crypto, etc.)
- Third-party integrations (except payment gateway)
- Performance/load testing
- Security penetration testing

### Assumptions
- Test environment mirrors production
- Payment gateway sandbox is functional
- Test data (users, products) is available

## Test Deliverables
- Test strategy document
- Test cases (manual)
- Smoke test checklist
- Automated test scripts
- Bug reports
- Test summary report

---

# Alcance de Testing - Flujo de Checkout E-commerce

## ¿Que es esto?
Este documento define que esta incluido y excluido del alcance de testing.

## Incluido en el Alcance ✅

### Proceso de Checkout
- Agregar productos al carrito
- Ver carrito y actualizar cantidades
- Aplicar codigos de descuento
- Ingresar informacion de envio
- Seleccionar metodo de envio
- Ingresar informacion de pago
- Revisar orden antes de enviar
- Completar compra
- Recibir confirmacion de orden

### Metodos de Pago
- Tarjeta de Credito/Debito (Visa, Mastercard)
- PayPal
- Transferencia bancaria

### Navegadores
- Chrome (ultimo)
- Firefox (ultimo)

### Escenarios de Usuario
- Checkout como invitado
- Checkout de usuario registrado
- Cliente recurrente con direccion guardada

## Fuera del Alcance ❌

### No Se Testea
- Aplicacion movil (solo web)
- Navegador Safari
- Metodos de pago internacionales (crypto, etc.)
- Integraciones de terceros (excepto pasarela de pago)
- Testing de rendimiento/carga
- Testing de seguridad penetration

## Entregables de Test
- Documento de estrategia de test
- Casos de prueba (manuales)
- Checklist de smoke test
- Scripts de test automatizados
- Reportes de bugs
- Reporte de resumen de test
