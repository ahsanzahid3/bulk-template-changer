import React from "react";
import { AppProvider, Card, Page } from "@shopify/polaris";
import FilterPanel from "./components/FilterPanel";
import ProductList from "./components/ProductList";
import TemplateSelector from "./components/TemplateSelector";

export default function App() {
  return (
    <AppProvider i18n={{}}>
      <Page title="Bulk Template Changer">
        <Card sectioned>
          <FilterPanel />
          <TemplateSelector />
          <ProductList />
        </Card>
      </Page>
    </AppProvider>
  );
}
