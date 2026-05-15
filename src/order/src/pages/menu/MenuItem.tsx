import { IonCard, IonCardHeader, IonCardSubtitle, IonCardTitle, IonText } from '@ionic/react';
import React from 'react';
import { getUserLang, t } from '@/utils/localization';
import { MenuItemType } from './components/types/menu';

export interface MenuItemProps {
  item: MenuItemType;
  onClick?: (item: MenuItemType) => void;
}

const MenuItem: React.FC<MenuItemProps> = ({ item, onClick }) => {
  const currentLang = getUserLang();
  const handleClick = () => {
    if (onClick) {
      onClick(item);
    }
  };

  return (
    <div>
      <IonCard onClick={handleClick}>
        <div
          style={{
            display: 'flex',
            justifyContent: 'center',
            alignItems: 'center',
            height: '200px',
            overflow: 'hidden',
          }}
        >
          <img
            alt={t(item.name, currentLang)}
            src={
              item?.imageUrls && item.imageUrls.length > 0 && item.imageUrls[0]
                ? item.imageUrls[0]
                : 'https://picsum.photos/400/400?grayscale'
            }
            style={{ 
              width: '100%', 
              height: '100%', 
              objectFit: 'cover'
            }}
            onError={(e) => {
              (e.target as HTMLImageElement).src = 'https://picsum.photos/400/400?grayscale';
            }}
          />
        </div>
        <IonCardHeader>
          <IonCardTitle>
            <IonText className='font-size-14'> {t(item.name, currentLang)}</IonText>
          </IonCardTitle>
          <IonCardSubtitle className='font-size-14'>${(item?.priceCents / 100).toFixed(2)}</IonCardSubtitle>
        </IonCardHeader>
      </IonCard>
    </div>
  );
};

export default MenuItem;
