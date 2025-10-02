import { useEffect } from 'react';

const useClickOutside = (
    ref: React.RefObject<HTMLElement>,
    exceptions: React.RefObject<HTMLElement>[] = [],
    callback: () => void
) => {
    useEffect(() => {
        const handleExceptions = (event: MouseEvent) => {
            if (exceptions.length > 0) {
                for (let i = 0; i < exceptions.length; i++) {
                    if (exceptions[i].current?.contains(event.target as Node)) {
                        return true;
                    }
                }
            }
            return false
        };

        const handleClickOutside = (event: MouseEvent) => {
            if (ref.current && !ref.current.contains(event.target as Node) && !handleExceptions(event)) {
                callback();
            }
        };

        document.addEventListener('mousedown', handleClickOutside);
        return () => {
            document.removeEventListener('mousedown', handleClickOutside);
        };
    }, [ref, exceptions, callback]);
};

export default useClickOutside;