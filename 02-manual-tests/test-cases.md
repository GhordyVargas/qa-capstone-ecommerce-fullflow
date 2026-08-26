# Manual Test Cases - E-commerce Checkout Flow

## What is this?
This document contains detailed manual test cases for the checkout functionality.

---

## Test Case 001: Add Product to Cart

**ID**: TC-001  
**Priority**: High  
**Type**: Functional  

### Preconditions
- User is on product detail page
- Product is in stock

### Test Steps

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click "Add to Cart" button | Button shows loading state |
| 2 | Wait for confirmation | Success message appears: "Product added to cart" |
| 3 | Check cart icon | Cart icon shows count increased by 1 |
| 4 | Navigate to cart page | Product appears in cart with correct details |

### Postconditions
- Product is in shopping cart
- Cart total is updated

---

## Test Case 002: Apply Discount Code

**ID**: TC-002  
**Priority**: High  
**Type**: Functional  

### Preconditions
- User has items in cart
- Valid discount code exists: "SAVE10"

### Test Steps

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page | Cart displays with items |
| 2 | Enter discount code in input field | Code is accepted |
| 3 | Click "Apply" button | Success message appears |
| 4 | Verify total price | Total is reduced by 10% |

### Postconditions
- Discount is applied to order total
- Discount code is shown in order summary

---

## Test Case 003: Complete Checkout with Credit Card

**ID**: TC-003  
**Priority**: Critical  
**Type**: End-to-End  

### Preconditions
- User has items in cart
- User is logged in (or guest checkout enabled)

### Test Steps

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click "Proceed to Checkout" | Checkout page loads |
| 2 | Enter shipping address | Form accepts valid data |
| 3 | Select shipping method | Method is selected, cost added |
| 4 | Enter credit card details | Form validates card number |
| 5 | Review order | All details are correct |
| 6 | Click "Place Order" | Order is processed |
| 7 | Verify confirmation page | Order confirmation appears with order number |
| 8 | Check email | Confirmation email received |

### Postconditions
- Order is created in system
- User receives confirmation email
- Cart is emptied

---

## Test Case 004: Checkout with Invalid Payment

**ID**: TC-004  
**Priority**: High  
**Type**: Negative  

### Preconditions
- User is at payment step of checkout

### Test Steps

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Enter invalid card number (1234567812345678) | Form shows validation error |
| 2 | Try to submit payment | Submission is blocked |
| 3 | Error message appears | "Invalid card number" message shown |

### Postconditions
- Order is NOT created
- User remains on payment page

---

## Test Case 005: Guest Checkout

**ID**: TC-005  
**Priority**: Medium  
**Type**: Functional  

### Preconditions
- User is not logged in
- Cart has items

### Test Steps

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click "Checkout" button | Guest checkout option appears |
| 2 | Select "Checkout as Guest" | Form for email and shipping appears |
| 3 | Enter email and shipping info | Form accepts data |
| 4 | Complete checkout | Order is created successfully |

### Postconditions
- Order is created without account
- User can track order with email

---

## Test Execution Notes

- **Environment**: Test environment (staging)
- **Browser**: Chrome latest
- **Test Data**: Use test users and test payment cards only
- **Status**: Mark each test as Pass/Fail with date and tester name

---

# Casos de Prueba Manuales - Flujo de Checkout E-commerce

## ¿Que es esto?
Este documento contiene casos de prueba manuales detallados para la funcionalidad de checkout.

---

## Caso de Prueba 001: Agregar Producto al Carrito

**ID**: TC-001  
**Prioridad**: Alta  
**Tipo**: Funcional  

### Precondiciones
- Usuario esta en pagina de detalle de producto
- Producto esta en stock

### Pasos de Prueba

| Paso | Accion | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en boton "Add to Cart" | Boton muestra estado de carga |
| 2 | Esperar confirmacion | Mensaje de exito aparece: "Product added to cart" |
| 3 | Verificar icono del carrito | Icono muestra contador aumentado en 1 |
| 4 | Navegar a pagina del carrito | Producto aparece en carrito con detalles correctos |

### Postcondiciones
- Producto esta en carrito de compras
- Total del carrito esta actualizado

---

## Caso de Prueba 002: Aplicar Codigo de Descuento

**ID**: TC-002  
**Prioridad**: Alta  
**Tipo**: Funcional  

### Precondiciones
- Usuario tiene items en carrito
- Codigo de descuento valido existe: "SAVE10"

### Pasos de Prueba

| Paso | Accion | Resultado Esperado |
|------|--------|-------------------|
| 1 | Navegar a pagina del carrito | Carrito muestra con items |
| 2 | Ingresar codigo de descuento en campo | Codigo es aceptado |
| 3 | Click en boton "Apply" | Mensaje de exito aparece |
| 4 | Verificar precio total | Total es reducido en 10% |

### Postcondiciones
- Descuento es aplicado al total de la orden
- Codigo de descuento se muestra en resumen de orden

---

## Caso de Prueba 003: Completar Checkout con Tarjeta de Credito

**ID**: TC-003  
**Prioridad**: Critica  
**Tipo**: End-to-End  

### Precondiciones
- Usuario tiene items en carrito
- Usuario esta logueado (o guest checkout habilitado)

### Pasos de Prueba

| Paso | Accion | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "Proceed to Checkout" | Pagina de checkout carga |
| 2 | Ingresar direccion de envio | Formulario acepta datos validos |
| 3 | Seleccionar metodo de envio | Metodo es seleccionado, costo agregado |
| 4 | Ingresar detalles de tarjeta de credito | Formulario valida numero de tarjeta |
| 5 | Revisar orden | Todos los detalles son correctos |
| 6 | Click en "Place Order" | Orden es procesada |
| 7 | Verificar pagina de confirmacion | Confirmacion de orden aparece con numero de orden |
| 8 | Verificar email | Email de confirmacion recibido |

### Postcondiciones
- Orden es creada en el sistema
- Usuario recibe email de confirmacion
- Carrito es vaciado

---

## Caso de Prueba 004: Checkout con Pago Invalido

**ID**: TC-004  
**Prioridad**: Alta  
**Tipo**: Negativo  

### Precondiciones
- Usuario esta en paso de pago del checkout

### Pasos de Prueba

| Paso | Accion | Resultado Esperado |
|------|--------|-------------------|
| 1 | Ingresar numero de tarjeta invalido (1234567812345678) | Formulario muestra error de validacion |
| 2 | Intentar enviar pago | Envio es bloqueado |
| 3 | Mensaje de error aparece | Mensaje "Invalid card number" mostrado |

### Postcondiciones
- Orden NO es creada
- Usuario permanece en pagina de pago

---

## Caso de Prueba 005: Guest Checkout

**ID**: TC-005  
**Prioridad**: Media  
**Tipo**: Funcional  

### Precondiciones
- Usuario no esta logueado
- Carrito tiene items

### Pasos de Prueba

| Paso | Accion | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en boton "Checkout" | Opcion de guest checkout aparece |
| 2 | Seleccionar "Checkout as Guest" | Formulario para email y envio aparece |
| 3 | Ingresar email e informacion de envio | Formulario acepta datos |
| 4 | Completar checkout | Orden es creada exitosamente |

### Postcondiciones
- Orden es creada sin cuenta
- Usuario puede rastrear orden con email

---

## Notas de Ejecucion de Pruebas

- **Entorno**: Entorno de test (staging)
- **Navegador**: Chrome ultimo
- **Datos de Prueba**: Usar solo usuarios test y tarjetas de pago test
- **Estado**: Marcar cada test como Pass/Fail con fecha y nombre del tester
