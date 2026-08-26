# Smoke Test Checklist - E-commerce Checkout

## What is this?
Quick validation checklist to verify critical checkout functionality before each test cycle.

---

## Smoke Test Checklist

**Date**: ___________  
**Tester**: ___________  
**Environment**: ___________

| # | Check | Expected Result | Pass/Fail | Notes |
|---|-------|-----------------|-----------|-------|
| 1 | Homepage loads | Page loads in < 3 seconds | ☐ | |
| 2 | Product search works | Search returns relevant results | ☐ | |
| 3 | Add to cart works | Product added, cart count updates | ☐ | |
| 4 | Cart page loads | Cart displays items correctly | ☐ | |
| 5 | Checkout button enabled | Button is clickable with items in cart | ☐ | |
| 6 | Checkout form loads | All fields are visible and editable | ☐ | |
| 7 | Payment form accepts valid card | No validation errors | ☐ | |
| 8 | Order confirmation appears | Confirmation page shows after purchase | ☐ | |
| 9 | Confirmation email received | Email arrives within 2 minutes | ☐ | |
| 10 | Cart is emptied after order | Cart shows 0 items after successful order | ☐ | |

---

## Pass/Fail Criteria

- **Pass**: All critical checks (1-10) must pass
- **Fail**: Any critical check fails - do not proceed with full testing

## If Any Check Fails:

1. Document the issue in bug report
2. Notify development team
3. Re-test after fix
4. Do not proceed with full test cycle until smoke tests pass

---

## Sign-off

**Smoke Test Result**: ☐ PASS / ☐ FAIL  

**Tester Signature**: ___________  

**Date**: ___________

---

# Checklist de Smoke Test - Checkout E-commerce

## ¿Que es esto?
Checklist de validacion rapida para verificar funcionalidad critica de checkout antes de cada ciclo de test.

---

## Checklist de Smoke Test

**Fecha**: ___________  
**Tester**: ___________  
**Entorno**: ___________

| # | Verificacion | Resultado Esperado | Pass/Fail | Notas |
|---|--------------|-------------------|-----------|-------|
| 1 | Homepage carga | Pagina carga en < 3 segundos | ☐ | |
| 2 | Busqueda de productos funciona | Busqueda retorna resultados relevantes | ☐ | |
| 3 | Agregar al carrito funciona | Producto agregado, contador de carrito actualiza | ☐ | |
| 4 | Pagina del carrito carga | Carrito muestra items correctamente | ☐ | |
| 5 | Boton de checkout habilitado | Boton es clickable con items en carrito | ☐ | |
| 6 | Formulario de checkout carga | Todos los campos son visibles y editables | ☐ | |
| 7 | Formulario de pago acepta tarjeta valida | Sin errores de validacion | ☐ | |
| 8 | Confirmacion de orden aparece | Pagina de confirmacion muestra despues de compra | ☐ | |
| 9 | Email de confirmacion recibido | Email llega en 2 minutos | ☐ | |
| 10 | Carrito es vaciado despues de orden | Carrito muestra 0 items despues de orden exitosa | ☐ | |

---

## Criterios de Pass/Fail

- **Pass**: Todas las verificaciones criticas (1-10) deben pasar
- **Fail**: Cualquier verificacion critica falla - no proceder con testing completo

## Si Alguna Verificacion Falla:

1. Documentar el problema en reporte de bug
2. Notificar al equipo de desarrollo
3. Re-testear despues del fix
4. No proceder con ciclo de test completo hasta que smoke tests pasen

---

## Aprobacion

**Resultado de Smoke Test**: ☐ PASS / ☐ FAIL  

**Firma del Tester**: ___________  

**Fecha**: ___________
