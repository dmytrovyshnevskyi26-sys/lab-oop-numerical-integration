"""Головний модуль запуску чисельного інтегрування."""

import math

from integrators import (
    RectangleIntegrator,
    SimpsonIntegrator,
    TrapezoidIntegrator,
)


def target_function(x):
    """Підінтегральна функція згідно з індивідуальним варіантом."""
    return math.sin(x) * math.exp(-(x ** 2))


def control_function(x):
    """Підінтегральна функція контрольного прикладу з усувною невизначеністю."""
    if abs(x) <= 1e-8:
        return -0.5
    return (math.cos(x) - 1.0) / (x ** 2)


def run_integrators(func, params, eps_values):
    """Запускає всі методи у єдиному циклі для заданих значень точності."""
    integrator_classes = [
        RectangleIntegrator,
        TrapezoidIntegrator,
        SimpsonIntegrator,
    ]
    integrators = [cls.from_dict(func, params) for cls in integrator_classes]

    for eps in eps_values:
        print(f"\n--- Точність eps = {eps} ---")
        for integrator in integrators:
            result = integrator.adaptive_integrate(eps=eps)
            print(
                f"{integrator} | "
                f"n_min = {result['n_min']} | "
                f"I = {result['value']:.7f} | "
                f"похибка ~ {result['error']:.2e}"
            )


def main():
    """Точка входу програми."""
    print("=== 1. Контрольний приклад: int_0^1 ((cos x - 1) / x^2) dx ===")
    control_params = {"a": 0.0, "b": 1.0}
    run_integrators(control_function, control_params, [1e-4])

    print("\n=== 2. Варіант №4: int_0^1 (sin x * exp(-x^2)) dx ===")
    variant_params = {"a": 0.0, "b": 1.0}
    run_integrators(target_function, variant_params, [1e-5, 1e-6])


if __name__ == "__main__":
    main()
