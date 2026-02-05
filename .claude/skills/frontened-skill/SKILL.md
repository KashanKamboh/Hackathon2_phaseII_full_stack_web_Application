---
name: frontend-skill
description: Build frontend pages, components, layouts, and styling using modern best practices.
---

# Frontend Skill – Pages, Components & Styling

## Instructions

1. **Page & Layout Structure**
   - Build pages with clear layout hierarchy
   - Use reusable layout components
   - Maintain consistent spacing and alignment
   - Support responsive breakpoints

2. **Component Development**
   - Create reusable, modular components
   - Keep components small and focused
   - Use props for flexibility and reusability
   - Follow clear naming conventions

3. **Styling**
   - Apply consistent typography and color systems
   - Use modern styling solutions (Tailwind CSS, CSS Modules, or styled components)
   - Implement responsive and mobile-first styles
   - Ensure accessible contrast and readability

## Best Practices

- Mobile-first design approach
- Reuse components instead of duplicating code
- Keep styling consistent across pages
- Avoid inline styles for complex layouts
- Use semantic HTML elements
- Ensure accessibility (keyboard navigation, labels, ARIA)

## Example Structure

```jsx
// Page
export default function Page() {
  return (
    <main className="container mx-auto px-4">
      <Header />
      <section className="grid gap-6 md:grid-cols-2">
        <Card title="Feature One" />
        <Card title="Feature Two" />
      </section>
    </main>
  );
}

// Component
function Card({ title }) {
  return (
    <div className="rounded-lg border p-4">
      <h2 className="text-xl font-semibold">{title}</h2>
      <p className="text-sm text-gray-600">Description text</p>
    </div>
  );
}
