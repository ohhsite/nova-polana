import { renderToString } from 'react-dom/server';
import App from './App';
export { services, faq, site } from './site.config';
export function render(path:string) { return renderToString(<App path={path}/>); }
